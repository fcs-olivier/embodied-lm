from clingo.application import clingo_main, Application 
from clingo import ast              # enables me to write ast.Function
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

DEBUG = None
display = None
max_nber_models = 1
witness = None

##########################   flags and parameters     ##################
#DEBUG = True
display = True
#witness = True
max_nber_models = 8
#dom = 'reals'
dom = 'ints'
xlim, ylim = 10, 10
display_time = 10
#########################################################


if DEBUG != True: DEBUG = False
if display != True: display = False


def SEP_neg_pred_obj(spatial_atom):
    pattern = r'(?P<neg>-)?(?P<pred>\w+)\((?P<args>.*?)\)'
    match = re.match(pattern, spatial_atom) 
    neg = match.group('neg')
    pred_as_key = match.group('pred')
    args_as_single_str = match.group('args')
    args = [obj.strip() for obj in args_as_single_str.split(',')]
    if len(args) == 1 :
        args_as_key = args[0]
    else:
        #args = tuple(arg.strip() for arg in args_str.split(','))
        args_as_key = tuple(args)
    #print("FROM SEP",type(args_str), args_str)
    return neg, pred_as_key, args_as_key   # neg= string or NONE,      pred_as_key = string      args_as_key = tuple of strings

    
#######################################  Constraint System (CS)  ############################################################

class ConstraintSystem:
    def __init__(self):
        self.s = Solver()
        self.push_depth = 0
        self.p = {}   # for instance: {'left_pp' : {('a','b'): left('a','b')},...}
        self.f = {}   # dictionary of z3 parametric variables
        self.theory = SpatialTheory()
        
        
        # copy the Herbrand Base into the Constraint System 
        for typedPred, all_poss_ground_objs in self.theory.herbrand_base.items() : 
            self.p[typedPred] = {}
            for seq_ground_objs in all_poss_ground_objs:
                # print(type(seq_ground_objs)) #out: tuple (even for singleton such as (a,))
                # print(seq_ground_objs) #out: tuple (even for singleton such as (a,))
                # print(type(typedPred))       #out: str
                # print(typedPred)       #out: str
                # print("*seq_ground_objs", *seq_ground_objs)
                #self.p[typedPred][seq_ground_objs] = Bool(f"{typedPred}({",".join(seq_ground_objs)})")
                self.p[typedPred][seq_ground_objs] = Bool(f"{typedPred}{seq_ground_objs}")
        #print("self.p", self.p)

        # fill dictionary self.f of z3 parametric variable
        for geo_sort in self.theory.geo_sorts:
            for param in SpatialTheory.BUILTIN_GEO_DEFS[geo_sort]:
                if param not in self.f: self.f[param] = {}
                for obj in self.theory.objs[geo_sort]:
                    if   dom == 'ints':   self.f[param][obj] = Int(f'{param}({obj})')
                    elif dom == 'reals':  self.f[param][obj] = Real(f'{param}({obj})')
        #print(self.f)

        # add all the relation definitions to the Z3 Constraint System
        for typedPred in self.p.keys(): 
            for objs in self.p[typedPred].keys():
                if isinstance(objs, str): # true if it is a unary relation (because arg of unary rel is a string)
                    c = SpatialTheory.BUILTIN_BASIC_PRED_DEFS[typedPred](self.p, self.f, objs)
                else: 
                    c = SpatialTheory.BUILTIN_BASIC_PRED_DEFS[typedPred](self.p, self.f, *objs)
                self.s.add(c)

        # ensure geometric validity
        for geo_sort in self.theory.geo_sorts & SpatialTheory.BUILTIN_VALIDITY_GEO_DEFS.keys():
            for obj in self.theory.objs[geo_sort]:
                c = SpatialTheory.BUILTIN_VALIDITY_GEO_DEFS[geo_sort](self.f, obj)
                self.s.add(c)
        self._only_first_cadran()
        self._apply_spaceLimits_to_objs()

    # constraints common to all applications
    def _only_first_cadran(self):
        for geo_sort in self.theory.geo_sorts:
            for obj in self.theory.objs[geo_sort]:
                c = SpatialTheory.BUILTIN_CONSTRAINTS_CADRAN[geo_sort](self.f, obj)
                self.s.add(c)
  
    def _apply_spaceLimits_to_objs(self):
        for geo_sort in self.theory.geo_sorts:
            for obj in self.theory.objs[geo_sort]:
                c = SpatialTheory.BUILTIN_CONSTRAINTS_SPACE_LIM[geo_sort](self.f, obj, self.theory.xlim, self.theory.ylim)
                self.s.add(c)
        

    ### displaying
    def show_all_constraints(self):
        print(self.s.assertions())
    
    def show_asserted_atoms(self):
        # Get all assertions from the solver
        all_assertions = [expr for expr in self.s.assertions()]
        # Filter to keep only boolean expressions without '==' and bounds constraints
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
        # Print the filtered constraints
        for expr in user_constraints:
            print(expr)

    # asserting a (positive or negated) atom
    def assert_atom(self, spatial_atom):
        neg, pred, objs = SEP_neg_pred_obj(spatial_atom)
        #if DEBUG : print("In assert_atom, pred", pred)
        #if DEBUG : print("In assert_atom, args", objs)
        if neg == None:
            self.s.add(self.p[pred][objs])
        elif neg == '-':
            #if DEBUG: print("In assert atom, adding ", Not(self.p[pred][objs[0], objs[1]]))
            self.s.add(Not(self.p[pred][objs]))
    
   
    # evaluating the CS with a (positive or negated) atom
    def eval_CS_with_atom(self, spatial_atom):
        if not self.is_CS_inconsistent_with(spatial_atom):   
            neg_spatial_atom = spatial_atom[1:] if spatial_atom[0] == '-' else '-'+spatial_atom      
            if not self.is_CS_inconsistent_with(neg_spatial_atom) :
                return 'indet'
            else:
                return 'implied'
        else:
            return 'inconsistent'
        
    def is_CS_inconsistent_with(self, spatial_atom):
        self.s.push()               # Save current state
        self.assert_atom(spatial_atom)    
        #if DEBUG : print("I check the consistency of the CS now with :")
        #if DEBUG: self.show_asserted_atoms()
        res = self.s.check() == unsat # NOTE True if it is inconsistent
        #if DEBUG : print("Check finished.")
        self.s.pop()               # Restore state
        return res

    
    # getting the model
    def get_model(self):
        if self.s.check() == unsat: # needed for having a model (push made it disappear), but normally, already checked that it is sat
            #if DEBUG : print("The constraint system is unsat!!!!!!!!!!!!!!!!!")
            return None, None
        else:
            model = self.s.model()
            true_atoms = [str(decl) for decl in model if is_true(model[decl])]
            pos_atoms = [atom for atom in true_atoms if atom[0] != '-']    # remove neg atoms, e.g., -left(a,b)
            if dom == 'ints':
                assignments = [f"{decl}={model[decl]}" for decl in model if isinstance(model[decl], (IntNumRef,))]
            elif dom == 'reals':
                assignments = [f"{decl}={model[decl].as_decimal(2)}" for decl in model if isinstance(model[decl], (IntNumRef, RatNumRef))]
            return pos_atoms, assignments
    
    
            
   
#######################################  propagator   #############################################################
class QSPropagator(Propagator):
    def __init__(self):
        self._l2t = {}
        self._t2l = {}
        self.theory = SpatialTheory()
        self.cs = ConstraintSystem()

    def init(self, init):
        if DEBUG : print("######### Entering INIT function of the propagator class")
        for prog_atom in init.symbolic_atoms:  # since everything is symbolic atom, we have to sort spatial and non spatial
            #print("prog_atom.symbol", prog_atom.symbol)
            atom = str(prog_atom.symbol)
            pattern_type = r'(\w+_['+SpatialTheory.BUILTIN_ALL_GEO_ABBR+r']+)\('  # keep a word that is after a _ and before a (. 
            res = re.findall(pattern_type, atom)
            if res:
                if res[0] in self.theory.preds_basic:
                    if not str(atom).startswith('-') :
                        lit = init.solver_literal(prog_atom.literal)
                        init.add_watch(lit)
                        self._l2t.setdefault(lit, []).append(str(atom))
                        self._t2l.setdefault(str(atom), []).append(lit)
                        init.add_watch(-lit)
                        self._l2t.setdefault(-lit, []).append("-"+str(atom))
                        self._t2l.setdefault("-"+str(atom), []).append(-lit)
                    elif str(atom).startswith('-') :
                        lit = init.solver_literal(prog_atom.literal)
                        init.add_watch(lit)
                        self._l2t.setdefault(lit, []).append(str(atom))
                        self._t2l.setdefault(str(atom), []).append(lit)
                        init.add_watch(-lit)
                        self._l2t.setdefault(-lit, []).append(str(atom).lstrip('-'))
                        self._t2l.setdefault(str(atom).lstrip('-'), []).append(-lit)
        if DEBUG : print("The CS has been initialized with: ")
        if DEBUG : self.cs.show_all_constraints()
        if DEBUG : print("The mapping of literals to atoms is :")
        if DEBUG: print("\n".join([f"Lit: {key} = {value}" for key, value in self._l2t.items()]))
    
    def propagate(self, ctl, changes):
        if DEBUG : print("######### Entering PROPAGATE function  ##############") 
        if DEBUG : print("Before changes, dec. level =", ctl.assignment.decision_level, "    Changes:", changes, "= ",self._l2t[changes[0]], "     Trail is ", list(ctl.assignment.trail) )
        #if DEBUG : print("The asserted atoms are :")
        #if DEBUG : self.cs.show_asserted_atoms()
        #if DEBUG : 
        #    for lit, atoms in self._l2t.items():
        #        print(f"Lit: {lit:2} = {atoms} is: {ctl.assignment.value(lit)}")
        
        if DEBUG : print("######### Start processing changes ")    
        for lit in changes : 
            if lit in self._l2t.keys() : 
                for spatial_atom in self._l2t[lit] : 
                    self.cs.s.push()
                    self.cs.push_depth += 1
                    if DEBUG : print("Push depth = ", self.cs.push_depth) 
                    if self.cs.is_CS_inconsistent_with(spatial_atom):
                        if DEBUG : print("Adding ",lit, "=", spatial_atom, "makes CS inconsistent. ")
                        if not ctl.assignment.has_conflict:
                            if ctl.add_nogood(list(ctl.assignment.trail)):ctl.propagate()
                    else: 
                        self.cs.assert_atom(spatial_atom)
                        if DEBUG : print("Atom successfully added to the CS: ", spatial_atom)  
                        #if DEBUG : print("The asserted atoms in the CS are :")
                        #if DEBUG : self.cs.show_asserted_atoms()
                        
        if DEBUG : print("######### Start testing free atoms for propagation ")          
        if not ctl.assignment.has_conflict:
            for lit, atoms in self._l2t.items():
                if ctl.assignment.is_free(lit):
                    for spatial_atom in atoms:
                        res = self.cs.eval_CS_with_atom(spatial_atom)
                        if res == 'inconsistent':
                            #if DEBUG : print("Adding ",lit, "=", spatial_atom, "makes CS inconsistent. Must set to FALSE. ----> Adding nogood: ", list(ctl.assignment.trail) + [lit])
                            if not ctl.assignment.has_conflict:
                                if ctl.add_nogood(list(ctl.assignment.trail) + [lit]):ctl.propagate()
                        elif res == 'implied':
                            #if DEBUG : print("Adding ",lit, "=", spatial_atom, "is necessary in CS. Must set to TRUE. ----> Adding clause: ", [-l for l in list(ctl.assignment.trail)] + [lit])
                            if not ctl.assignment.has_conflict:
                                if ctl.add_clause([-l for l in list(ctl.assignment.trail)] + [lit]):ctl.propagate()
                        else:
                            #if DEBUG : print("Adding ",lit, "=",spatial_atom , "is open")
                            pass
            #if DEBUG : 
            #    for lit, atoms in self._l2t.items():
            #        print("Lit ",lit,"=",atoms, "is     : ", ctl.assignment.value(lit))
            if DEBUG: print("######### End of propagate function")


    def check(self, control):
        if DEBUG: print("######### Entering CHECK function")
        return True


    def on_model(self, model):
        if DEBUG : print("######### Entering ON_MODEL function")
        true_atoms, assignments = self.cs.get_model()
        if DEBUG : print("z3 True atoms : ", true_atoms)
        if witness == True:
            if assignments != None : 
                assignments.sort() # sort alphabetically the params
                model.extend([symbol.Function("ASSIGNMENT :{")])
                for assignment in assignments:
                    model.extend([symbol.Function(str(assignment))])
                model.extend([symbol.Function("}")])
                model.extend([symbol.Function(str('\n'), [])])
            else:
                if DEBUG : print("No model found")
                if DEBUG : self.cs.show_asserted_atoms()
        return assignments


    def undo(self, thread_id, assign, changes):
        if DEBUG : print("######### Entering UNDO function ##############")
        if DEBUG : print("Undo dec. level = ", assign.decision_level, "      Changes:", changes, "= ",self._l2t[changes[0]], "     Trail is ", list(assign.trail) )
        for lit in changes : 
            if lit in self._l2t.keys() : 
                for spatial_atom in self._l2t[lit] : 
                    #if DEBUG : print("Asserted atoms in z3 are : ")
                    #if DEBUG : self.cs.show_asserted_atoms()
                    #if DEBUG : print("Undo ", lit, "=", spatial_atom)
                    self.cs.s.pop()
                    self.cs.push_depth -= 1
                    #if DEBUG : print("Push depth = ", self.cs.push_depth) 
                    #if DEBUG : print("Asserted atoms in z3 are : ")
                    #if DEBUG : self.cs.show_asserted_atoms()
   


     
#######################################  parser   #############################################################
class SpatialTheoryParser:
    def __init__(self):
        self.theory = SpatialTheory()

    def extract_spatial_theory_info(self, program_str):
        """Parse the input program string to extract spatial predicates and objects"""
        errors = []
        lines = program_str.strip().split('\n')
        for line in lines:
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
                    for letter_in_suffix, obj in zip(pred_type_abbr, objs) : 
                        self.theory.add_object(letter_in_suffix, obj) if obj != "_" and obj[0].islower() else None
            # collect declared objs by point(a;b). etc
            pattern_typedObjs = re.compile(r'('+'|'.join(self.theory.BUILTIN_GEO_SORTS) +r')\((.*?)\)')
            atoms_declaring_sort = re.findall(pattern_typedObjs, line)
            for sort_objs_pair in atoms_declaring_sort: 
                sort = sort_objs_pair[0]
                objs = [obj.strip() for obj in sort_objs_pair[1].split(';')]
                # below prevent the error where the person use , instead of ; in the 2 lines below
                # if [obj.strip() for obj in sort_objs_pair[1].split(',')]: print("You used ',', maybe we meant to use ';'")
                for obj in objs : self.theory.add_object(sort, obj) if obj != "_" and obj[0].islower() else None 
        return errors

    def get_typedObjs_from_grounded(self, seed_ctl_grounded):  # resulting from rules like    left_pp(P1,P2) :- ...
        for atom in seed_ctl_grounded.symbolic_atoms:
            atom = str(atom.symbol)
            # from grounded relations
            pattern_predType_objs = re.compile(r'\w+_(['+SpatialTheory.BUILTIN_ALL_GEO_ABBR+r']+)\((.*?)\)')  
            matches = re.findall(pattern_predType_objs, atom)
            for predType_objs in matches:
                pred_type_abbr = predType_objs[0]
                objs = [obj.strip() for obj in predType_objs[1].split(',')]
                for letter_in_suffix, obj in zip(pred_type_abbr, objs) : 
                    self.theory.add_object(letter_in_suffix, obj)  # everything is ground here so no need to check for upper case
            # from grounded sort declarations (e.g. point(P):-person(P).)
            pattern_typedObjs = re.compile(r'('+'|'.join(self.theory.BUILTIN_GEO_SORTS) +r')\((.*?)\)')
            matches = re.findall(pattern_typedObjs, atom)
            for sort_objs_pair in matches:
                sort = sort_objs_pair[0]
                obj = sort_objs_pair[1]
                self.theory.add_object(sort, obj) 


#######################################  application   #############################################################
class ClingdiaApp(Application):
    def __init__(self):
        self._propagator = None
        self.parser = SpatialTheoryParser()
        self.theory = SpatialTheory()
        self.displayer = Displayer(display_time)
        self.answers = []    # enables to get answers out of clingdia with app.answers when using clingo as an package

    def on_model(self, model):
        self.answers.append([str(atom) for atom in model.symbols(shown=True)])
        assignments = self._propagator.on_model(model)
        if DEBUG : print("assignement is ", assignments)
        self.displayer.add_solution(assignments)
        

    def main(self, ctl, files):
        if DEBUG:
            print("@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@  NEW LAUNCH DEBUG MODE  @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@")
            print("@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@")
        with open(files[0], 'r') as file: 
            input_prog = file.read()
        error = self.parser.extract_spatial_theory_info(input_prog)
        if error:
            print(error)
            return 1
        for compound_pred in self.theory.preds_compound : 
            input_prog += SpatialTheory.BUILTIN_COMPOUND_PRED_DEFS[compound_pred]
        self.parser.extract_spatial_theory_info(input_prog)
        seed_ctl = Control(["-Wno-atom-undefined"])
        seed_ctl.add("base", [], input_prog)  # Use add() with program content
        seed_ctl.ground([("base", [])]) 
        self.parser.get_typedObjs_from_grounded(seed_ctl)
        self.theory.compute_derived_attributes()
        if DEBUG : print("Objects of the theory are : ", self.theory.objs)
        if DEBUG : print("Herbrand base of the theory is : ", self.theory.herbrand_base)
        self.theory.set_space_limits(xlim, ylim)
        # Start with the main ctl
        self._propagator = QSPropagator()
        ctl.register_propagator(self._propagator)
        ctl.add("base", [], input_prog)  
        for typedPred, all_poss_ground_objs in self.theory.herbrand_base.items() : 
            for seq_ground_objs in all_poss_ground_objs:
                if isinstance(seq_ground_objs, str): # true if it is a unary relation (because arg of unary rel is a string)
                    ctl.add("base", [], '{'+f'{typedPred}({seq_ground_objs})'+'}.')
                else: 
                    ctl.add("base", [], '{'+f'{typedPred}({','.join(seq_ground_objs)})'+'}.')
        for geo_sort in self.theory.geo_sorts:
            for obj in self.theory.objs[geo_sort] : 
                ctl.add("base", [], f'{geo_sort}({obj}).')
        ctl.ground([("base", [])])
        ctl.solve(on_model=self.on_model)
        if display == True:
            self.displayer.display(xlim, ylim, self.theory.objs)
        # print("List of answers is: ", self.answers)
        
if __name__ == "__main__":
    #if DEBUG:print("I'm entering the main")
    #clingo_args = ["clingdia/clingdia_input.lp", str(max_nber_models), "-Wno-atom-undefined", "--quiet=1", "--project=show", "--enum-mode=cautious"]
    #clingo_args = ["clingdia/clingdia_input.lp", str(max_nber_models), "-Wno-atom-undefined", "--enum-mode=cautious"]

    clingo_args = ["clingdia/clingdia_input.lp", str(max_nber_models), "-Wno-atom-undefined"]
    clingo_main(ClingdiaApp(), clingo_args) 
    

# Get the input file from command line, or use default   python main.py  # OR: python main.py > /Users/folivier/Desktop/myfile.lp
#input_file = sys.argv[1] if len(sys.argv) > 1 else "input.lp"

# Build arguments based on your internal parameters
#clingo_args = [input_file, str(max_nber_models), "-Wno-atom-undefined"]
#clingo_args = [input_file, str(max_nber_models), "-V0", "-Wno-atom-undefined", "--project=show", "--enum-mode=cautious"]

# Call your main function
#clingo_main(QSApp(), clingo_args)

