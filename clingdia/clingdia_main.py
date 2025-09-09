from clingo.application import clingo_main, Application 
from clingo import symbol           # enables me to write symbol.Function
from clingo.propagator import Propagator
from clingo.control import Control
from z3 import Real, Reals, Solver, sat, unsat, solve, Bool, And, Or, Not, Int, Ints, If
from z3 import is_true, IntNumRef, RatNumRef, BoolSort
from collections import defaultdict
import sys
import os
# Add the project root to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))
try:
    # Try relative imports first
    from displayer import Displayer
    from spatial_theory import SpatialTheory
except ImportError:
    # Fall back to absolute imports
    from clingdia.displayer import Displayer
    from clingdia.spatial_theory import SpatialTheory

import datetime
import re

# Configuration parameters
MAX_MODELS = 8
DOMAIN = 'ints'  # 'ints' or 'reals'
XLIM, YLIM = 10, 10
DISPLAY_TIME = 10
DISPLAY = False
WITNESS = False


def SEP_neg_pred_obj(spatial_atom):
    """Separates negation, predicate name, and arguments from a spatial atom string"""
    pattern = r'(?P<neg>-)?(?P<pred>\w+)\((?P<args>.*?)\)'
    match = re.match(pattern, spatial_atom) 
    neg = match.group('neg')
    pred_as_key = match.group('pred')
    args_as_single_str = match.group('args')
    args = [obj.strip() for obj in args_as_single_str.split(',')]
    if len(args) == 1:
        args_as_key = args[0]
    else:
        args_as_key = tuple(args)
    return neg, pred_as_key, args_as_key   # neg=string or None, pred_as_key=string, args_as_key=tuple of strings

    
class ConstraintSystem:
    """Z3-based constraint system for spatial reasoning"""
    
    def __init__(self):
        self.s = Solver()
        self.push_depth = 0
        self.p = {}   # predicate mapping: {'left_pp' : {('a','b'): left('a','b')},...}
        self.f = {}   # dictionary of z3 parametric variables
        self.theory = SpatialTheory()
        
        # Copy the Herbrand Base into the Constraint System 
        for typedPred, all_poss_ground_objs in self.theory.herbrand_base.items():
            self.p[typedPred] = {}
            for seq_ground_objs in all_poss_ground_objs:
                self.p[typedPred][seq_ground_objs] = Bool(f"{typedPred}{seq_ground_objs}")

        # Fill dictionary self.f of z3 parametric variables
        for geo_sort in self.theory.geo_sorts:
            for param in SpatialTheory.BUILTIN_GEO_DEFS[geo_sort]:
                if param not in self.f: 
                    self.f[param] = {}
                for obj in self.theory.objs[geo_sort]:
                    if DOMAIN == 'ints':
                        self.f[param][obj] = Int(f'{param}({obj})')
                    elif DOMAIN == 'reals':
                        self.f[param][obj] = Real(f'{param}({obj})')

        # Add all the relation definitions to the Z3 Constraint System
        for typedPred in self.p.keys():
            for objs in self.p[typedPred].keys():
                if isinstance(objs, str):  # unary relation
                    c = SpatialTheory.BUILTIN_BASIC_PRED_DEFS[typedPred](self.p, self.f, objs)
                else: 
                    c = SpatialTheory.BUILTIN_BASIC_PRED_DEFS[typedPred](self.p, self.f, *objs)
                self.s.add(c)

        # Ensure geometric validity
        for geo_sort in self.theory.geo_sorts & SpatialTheory.BUILTIN_VALIDITY_GEO_DEFS.keys():
            for obj in self.theory.objs[geo_sort]:
                c = SpatialTheory.BUILTIN_VALIDITY_GEO_DEFS[geo_sort](self.f, obj)
                self.s.add(c)
        
        self._only_first_cadran()
        self._apply_spaceLimits_to_objs()

    def _only_first_cadran(self):
        """Constraint objects to the first quadrant (positive coordinates)"""
        for geo_sort in self.theory.geo_sorts:
            for obj in self.theory.objs[geo_sort]:
                c = SpatialTheory.BUILTIN_CONSTRAINTS_CADRAN[geo_sort](self.f, obj)
                self.s.add(c)
  
    def _apply_spaceLimits_to_objs(self):
        """Apply space boundary constraints to all objects"""
        for geo_sort in self.theory.geo_sorts:
            for obj in self.theory.objs[geo_sort]:
                c = SpatialTheory.BUILTIN_CONSTRAINTS_SPACE_LIM[geo_sort](self.f, obj, self.theory.xlim, self.theory.ylim)
                self.s.add(c)

    def show_all_constraints(self):
        """Display all constraints in the solver"""
        print(self.s.assertions())
    
    def show_asserted_atoms(self):
        """Display only user-asserted atoms (excluding internal constraints)"""
        all_assertions = [expr for expr in self.s.assertions()]
        user_constraints = []
        for expr in all_assertions:
            # Skip expressions with equality
            if str(expr).find('==') != -1:
                continue
            # Skip bounds constraints (those with '>=' for coordinates)
            if expr.decl().name() == '>=' or expr.decl().name() == '<=':
                continue
            # Keep only boolean expressions
            if expr.sort() == BoolSort():
                user_constraints.append(expr)
        for expr in user_constraints:
            print(expr)

    def assert_atom(self, spatial_atom):
        """Assert a positive or negated spatial atom to the constraint system"""
        neg, pred, objs = SEP_neg_pred_obj(spatial_atom)
        if neg == None:
            self.s.add(self.p[pred][objs])
        elif neg == '-':
            self.s.add(Not(self.p[pred][objs]))
   
    def eval_CS_with_atom(self, spatial_atom):
        """Evaluate constraint system consistency with a spatial atom"""
        if not self.is_CS_inconsistent_with(spatial_atom):   
            neg_spatial_atom = spatial_atom[1:] if spatial_atom[0] == '-' else '-'+spatial_atom      
            if not self.is_CS_inconsistent_with(neg_spatial_atom):
                return 'indet'
            else:
                return 'implied'
        else:
            return 'inconsistent'
        
    def is_CS_inconsistent_with(self, spatial_atom):
        """Check if adding a spatial atom would make the constraint system inconsistent"""
        self.s.push()               # Save current state
        self.assert_atom(spatial_atom)    
        res = self.s.check() == unsat # True if inconsistent
        self.s.pop()               # Restore state
        return res
    
    def get_model(self):
        """Get a satisfying model from the constraint system"""
        if self.s.check() == unsat:
            return None, None
        else:
            model = self.s.model()
            true_atoms = [str(decl) for decl in model if is_true(model[decl])]
            pos_atoms = [atom for atom in true_atoms if atom[0] != '-']    # remove negative atoms
            if DOMAIN == 'ints':
                assignments = [f"{decl}={model[decl]}" for decl in model if isinstance(model[decl], (IntNumRef,))]
            elif DOMAIN == 'reals':
                assignments = [f"{decl}={model[decl].as_decimal(2)}" for decl in model if isinstance(model[decl], (IntNumRef, RatNumRef))]
            return pos_atoms, assignments


class QSPropagator(Propagator):
    """Quasi-spatial propagator for integrating Z3 constraint solving with Clingo"""
    
    def __init__(self):
        self._l2t = {}  # literal to theory atom mapping
        self._t2l = {}  # theory atom to literal mapping
        self.theory = SpatialTheory()
        self.cs = ConstraintSystem()

    def init(self, init):
        """Initialize the propagator by setting up watches for spatial atoms"""
        for prog_atom in init.symbolic_atoms:
            atom = str(prog_atom.symbol)
            pattern_type = r'(\w+_['+SpatialTheory.BUILTIN_ALL_GEO_ABBR+r']+)\('
            res = re.findall(pattern_type, atom)
            if res:
                if res[0] in self.theory.preds_basic:
                    if not str(atom).startswith('-'):
                        lit = init.solver_literal(prog_atom.literal)
                        init.add_watch(lit)
                        self._l2t.setdefault(lit, []).append(str(atom))
                        self._t2l.setdefault(str(atom), []).append(lit)
                        init.add_watch(-lit)
                        self._l2t.setdefault(-lit, []).append("-"+str(atom))
                        self._t2l.setdefault("-"+str(atom), []).append(-lit)
                    elif str(atom).startswith('-'):
                        lit = init.solver_literal(prog_atom.literal)
                        init.add_watch(lit)
                        self._l2t.setdefault(lit, []).append(str(atom))
                        self._t2l.setdefault(str(atom), []).append(lit)
                        init.add_watch(-lit)
                        self._l2t.setdefault(-lit, []).append(str(atom).lstrip('-'))
                        self._t2l.setdefault(str(atom).lstrip('-'), []).append(-lit)
    
    def propagate(self, ctl, changes):
        """Propagate constraints when literals are assigned"""
        # Process changes - assert atoms to constraint system
        for lit in changes:
            if lit in self._l2t.keys():
                for spatial_atom in self._l2t[lit]:
                    self.cs.s.push()
                    self.cs.push_depth += 1
                    if self.cs.is_CS_inconsistent_with(spatial_atom):
                        if not ctl.assignment.has_conflict:
                            if ctl.add_nogood(list(ctl.assignment.trail)):
                                ctl.propagate()
                    else: 
                        self.cs.assert_atom(spatial_atom)
                        
        # Test free atoms for propagation
        if not ctl.assignment.has_conflict:
            for lit, atoms in self._l2t.items():
                if ctl.assignment.is_free(lit):
                    for spatial_atom in atoms:
                        res = self.cs.eval_CS_with_atom(spatial_atom)
                        if res == 'inconsistent':
                            if not ctl.assignment.has_conflict:
                                if ctl.add_nogood(list(ctl.assignment.trail) + [lit]):
                                    ctl.propagate()
                        elif res == 'implied':
                            if not ctl.assignment.has_conflict:
                                if ctl.add_clause([-l for l in list(ctl.assignment.trail)] + [lit]):
                                    ctl.propagate()

    def check(self, control):
        """Check consistency (required by Propagator interface)"""
        return True

    def on_model(self, model):
        """Handle found models and optionally add witness information"""
        true_atoms, assignments = self.cs.get_model()
        if WITNESS and assignments is not None:
            assignments.sort()  # sort alphabetically
            model.extend([symbol.Function("ASSIGNMENT :{")])
            for assignment in assignments:
                model.extend([symbol.Function(str(assignment))])
            model.extend([symbol.Function("}")])
            model.extend([symbol.Function(str('\n'), [])])
        return assignments

    def undo(self, thread_id, assign, changes):
        """Undo constraint assertions when backtracking"""
        for lit in changes:
            if lit in self._l2t.keys():
                for spatial_atom in self._l2t[lit]:
                    self.cs.s.pop()
                    self.cs.push_depth -= 1


class SpatialTheoryParser:
    """Parser for extracting spatial theory information from ASP programs"""
    
    def __init__(self):
        self.theory = SpatialTheory()

    def extract_spatial_theory_info(self, program_str):
        """Parse the input program string to extract spatial predicates and objects"""
        errors = []
        lines = program_str.strip().split('\n')
        for line in lines:
            # Extract spatial predicates and their objects
            pattern_typedPred_objs = re.compile(r'(\w+_['+SpatialTheory.BUILTIN_ALL_GEO_ABBR+r']+)\((.*?)\)') 
            matches = re.findall(pattern_typedPred_objs, line)
            if matches:
                for typedPred_objs in matches:
                    typedPred = typedPred_objs[0]
                    if typedPred not in self.theory.BUILTIN_PREDS:
                        errors.append(f"ERROR: Predicate {typedPred} not available as a built-in predicate.")
                    else:
                        self.theory.add_predicate(typedPred)
                    pred_type_abbr = typedPred.split('_')[-1]
                    objs = [obj.strip() for obj in typedPred_objs[1].split(',')]
                    for letter_in_suffix, obj in zip(pred_type_abbr, objs):
                        if obj != "_" and obj[0].islower():
                            self.theory.add_object(letter_in_suffix, obj)
            
            # Collect declared objects by point(a;b) etc
            pattern_typedObjs = re.compile(r'('+'|'.join(self.theory.BUILTIN_GEO_SORTS) +r')\((.*?)\)')
            atoms_declaring_sort = re.findall(pattern_typedObjs, line)
            for sort_objs_pair in atoms_declaring_sort:
                sort = sort_objs_pair[0]
                objs = [obj.strip() for obj in sort_objs_pair[1].split(';')]
                for obj in objs:
                    if obj != "_" and obj[0].islower():
                        self.theory.add_object(sort, obj)
        return errors

    def get_typedObjs_from_grounded(self, seed_ctl_grounded):
        """Extract objects from grounded atoms (e.g., from rules like left_pp(P1,P2) :- ...)"""
        for atom in seed_ctl_grounded.symbolic_atoms:
            atom = str(atom.symbol)
            # From grounded relations
            pattern_predType_objs = re.compile(r'\w+_(['+SpatialTheory.BUILTIN_ALL_GEO_ABBR+r']+)\((.*?)\)')  
            matches = re.findall(pattern_predType_objs, atom)
            for predType_objs in matches:
                pred_type_abbr = predType_objs[0]
                objs = [obj.strip() for obj in predType_objs[1].split(',')]
                for letter_in_suffix, obj in zip(pred_type_abbr, objs):
                    self.theory.add_object(letter_in_suffix, obj)  # everything is ground here
            
            # From grounded sort declarations (e.g., point(P):-person(P).)
            pattern_typedObjs = re.compile(r'('+'|'.join(self.theory.BUILTIN_GEO_SORTS) +r')\((.*?)\)')
            matches = re.findall(pattern_typedObjs, atom)
            for sort_objs_pair in matches:
                sort = sort_objs_pair[0]
                obj = sort_objs_pair[1]
                self.theory.add_object(sort, obj)


class ClingdiaApp(Application):
    """Main application class for Clingdia spatial reasoning system"""
    
    def __init__(self):
        self._propagator = None
        self.parser = SpatialTheoryParser()
        self.theory = SpatialTheory()
        self.theory.reset()  # Force reset the singleton
        self.displayer = Displayer(DISPLAY_TIME)
        self.answers = []    # enables to get answers out of clingdia when using clingo as a package

    def on_model(self, model):
        """Handle each found model"""
        self.answers.append([str(atom) for atom in model.symbols(shown=True)])
        assignments = self._propagator.on_model(model)
        self.displayer.add_solution(assignments)

    def main(self, ctl, files):
        """Main execution function"""
        # Read input program
        with open(files[0], 'r') as file: 
            input_prog = file.read()
        
        # Parse spatial theory information
        error = self.parser.extract_spatial_theory_info(input_prog)
        if error:
            print(error)
            return 1
        
        # Add compound predicate definitions
        for compound_pred in self.theory.preds_compound:
            input_prog += SpatialTheory.BUILTIN_COMPOUND_PRED_DEFS[compound_pred]
        
        self.parser.extract_spatial_theory_info(input_prog)
        
        # Initial grounding to extract all objects
        seed_ctl = Control(["-Wno-atom-undefined"])
        seed_ctl.add("base", [], input_prog)
        seed_ctl.ground([("base", [])]) 
        self.parser.get_typedObjs_from_grounded(seed_ctl)
        self.theory.compute_derived_attributes()
        self.theory.set_space_limits(XLIM, YLIM)
        
        # Set up main control with propagator
        self._propagator = QSPropagator()
        ctl.register_propagator(self._propagator)
        ctl.add("base", [], input_prog)  
        
        # Add choice rules for all possible spatial atoms
        for typedPred, all_poss_ground_objs in self.theory.herbrand_base.items():
            for seq_ground_objs in all_poss_ground_objs:
                if isinstance(seq_ground_objs, str):  # unary relation
                    ctl.add("base", [], '{'+f'{typedPred}({seq_ground_objs})'+'}.')
                else: 
                    ctl.add("base", [], '{'+f'{typedPred}({','.join(seq_ground_objs)})'+'}.')
        
        # Add object type declarations
        for geo_sort in self.theory.geo_sorts:
            for obj in self.theory.objs[geo_sort]:
                ctl.add("base", [], f'{geo_sort}({obj}).')
        
        # Ground and solve
        ctl.ground([("base", [])])
        ctl.solve(on_model=self.on_model)
        
        # Display results if enabled
        if DISPLAY:
            self.displayer.display(XLIM, YLIM, self.theory.objs)
        

if __name__ == "__main__":
    # Configuration for use with EMBODIED-LM
    clingo_args = ["clingdia/clingdia_input.lp", str(MAX_MODELS), "-Wno-atom-undefined", "--enum-mode=cautious"]
    clingo_main(ClingdiaApp(), clingo_args)