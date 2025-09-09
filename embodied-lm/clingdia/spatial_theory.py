
from z3 import And, Or, If
from itertools import product
#from rels.point_point import point_point


class SpatialTheory:
    _instance = None
    BUILTIN_LETTER2GEO = {'p': 'point', 'c': 'circ', 'l': 'line', 'r' : 'rect'}
    BUILTIN_GEO_DEFS = {'point': {'x', 'y'}, 
                        'circ' : {'x', 'y', 'r'},
                        'line' : {'x_start', 'y_start', 'x_end', 'y_end'},
                        'rect' : {'left_side', 'right_side', 'bottom', 'top'}}
    BUILTIN_VALIDITY_GEO_DEFS = {'circ' : lambda f, C: f['r'][C] > 0,
                                 'line' : lambda f, L: And(Or(f['x_start'][L]!=f['x_end'][L], f['y_start'][L]!=f['y_end'][L]),
                                                           Or(f['y_start'][L] == f['y_end'][L], f['x_start'][L] == f['x_end'][L])),
                                 'rect' : lambda f, R: And(f['bottom'][R] < f['top'][R], f['left_side'][R] < f['right_side'][R])}
    BUILTIN_CONSTRAINTS_CADRAN = {'point' : lambda f, P: And(f['x'][P] >= 0, 
                                                             f['y'][P] >= 0),
                                  'circ'  : lambda f, C: And(f['x'][C] - f['r'][C] >= 0, 
                                                             f['y'][C] - f['r'][C] >= 0),
                                  'line'  : lambda f, L: And(f['x_start'][L] >= 0,
                                                             f['y_start'][L] >= 0,
                                                             f['x_end'][L] >= 0,
                                                             f['y_end'][L] >= 0),
                                  'rect'  : lambda f, R: And(f['bottom'][R] >= 0,
                                                             f['left_side'][R] >= 0)}
    BUILTIN_CONSTRAINTS_SPACE_LIM = {'point': lambda f, P, xlim, ylim: And(f['x'][P] <= xlim, 
                                                                           f['y'][P] <= ylim),
                                     'circ' : lambda f, C, xlim, ylim: And(f['x'][C] + f['r'][C] <= xlim,
                                                                           f['y'][C] + f['r'][C] <= ylim),
                                     'line' : lambda f, L, xlim, ylim: And(f['x_start'][L] <= xlim,
                                                                           f['y_start'][L] <= ylim,
                                                                           f['x_end'][L] <= xlim,
                                                                           f['y_end'][L] <= ylim),
                                     'rect'  : lambda f, R, xlim, ylim: And(f['top'][R] <= ylim,
                                                                            f['right_side'][R] <= xlim)}

    BUILTIN_BASIC_PRED_DEFS = {
    ### point - point
    'left_pp': lambda p, f, P1, P2: p['left_pp'][P1,P2] == False if P1 == P2 else 
                                    p['left_pp'][P1,P2] == (f['x'][P1] < f['x'][P2]),
    
    'right_pp': lambda p, f, P1, P2: p['right_pp'][P1,P2] == False if P1 == P2 else 
                                         p['right_pp'][P1,P2] == (f['x'][P1] > f['x'][P2]),
    
    'above_pp': lambda p, f, P1, P2: p['above_pp'][P1,P2] == False if P1 == P2 else 
        p['above_pp'][P1,P2] == (f['y'][P1] < f['y'][P2]),
    
    'below_pp': lambda p, f, P1, P2: p['below_pp'][P1,P2] == False if P1 == P2 else 
        p['below_pp'][P1,P2] == (f['y'][P1] > f['y'][P2]),
    
    'left_aligned_pp': lambda p, f, P1, P2: p['left_aligned_pp'][P1,P2] == False if P1 == P2 else 
        p['left_aligned_pp'][P1,P2] == And(f['x'][P1] < f['x'][P2],f['y'][P1] == f['y'][P2]),
    
    'right_aligned_pp': lambda p, f, P1, P2: p['right_aligned_pp'][P1,P2] == False if P1 == P2 else 
        p['right_aligned_pp'][P1,P2] == And(f['x'][P1] > f['x'][P2],f['y'][P1] == f['y'][P2]),
    
    'above_aligned_pp': lambda p, f, P1, P2: p['above_aligned_pp'][P1,P2] == False if P1 == P2 else 
        p['above_aligned_pp'][P1,P2] == And(f['x'][P1] == f['x'][P2],f['y'][P1] < f['y'][P2]),
    
    'below_aligned_pp': lambda p, f, P1, P2: p['below_aligned_pp'][P1,P2] == False if P1 == P2 else 
        p['below_aligned_pp'][P1,P2] == And(f['x'][P1] == f['x'][P2],f['y'][P1] > f['y'][P2]),

    'samePlace_pp': lambda p, f, P1, P2: p['samePlace_pp'][P1,P2] == False if P1 == P2 else 
        p['samePlace_pp'][P1,P2] == And(f['x'][P1] == f['x'][P2], f['y'][P1] == f['y'][P2]),
    
    'horizontally_aligned_pp': lambda p, f, P1, P2: p['horizontally_aligned_pp'][P1,P2] == False if P1 == P2 else
           p['horizontally_aligned_pp'][P1,P2] == f['y'][P1] == f['y'][P2],

    ### circle - circle
    "inside_cc": lambda p, f, C1, C2: p['inside_cc'][C1,C2] == False if C1 == C2 else 
         p['inside_cc'][C1,C2] == And(f['r'][C1] < f['r'][C2],
          (f['x'][C1] - f['x'][C2])**2 + (f['y'][C1] - f['y'][C2])**2 <= (f['r'][C1] - f['r'][C2])**2),
    
    'disconnected_cc': lambda p, f, C1, C2: p['disconnected_cc'][C1,C2] == False if C1 == C2 else 
         p['disconnected_cc'][C1,C2] == (
            (f['x'][C1] - f['x'][C2])**2 + (f['y'][C1] - f['y'][C2])**2 > (f['r'][C1] + f['r'][C2])**2),
    
    'samePlace_cc': lambda p, f, C1, C2: p['samePlace_cc'][C1,C2] == False if C1 == C2 else 
        p['samePlace_cc'][C1,C2] == And(f['x'][C1] == f['x'][C2], f['y'][C1] == f['y'][C2]),
    

    ### line - line
    'parallel_ll': lambda p, f, L1, L2: p['parallel_ll'][L1,L2] == False if L1 == L2 else 
           p['parallel_ll'][L1,L2] == ((f['y_end'][L1] - f['y_start'][L1]) * (f['x_end'][L2] - f['x_start'][L2]) == 
                                (f['y_end'][L2] - f['y_start'][L2]) * (f['x_end'][L1] - f['x_start'][L1])),

    ### line - point
    'startsAt_lp': lambda p, f, L1, P2: p['startsAt_lp'][L1,P2] == And(
                                    f['x_start'][L1] == f['x'][P2], 
                                    f['y_start'][L1] == f['y'][P2]
                                ),
    
    'endsAt_lp': lambda p, f, L1, P2: p['endsAt_lp'][L1,P2] == And(
                                    f['x_end'][L1] == f['x'][P2], 
                                    f['y_end'][L1] == f['y'][P2]
                                ),
    
    
    # line
    'horizontal_l': lambda p, f, L: p['horizontal_l'][L] == (f['y_start'][L] == f['y_end'][L]),

    'vertical_l': lambda p, f, L: p['vertical_l'][L] == (f['x_start'][L] == f['x_end'][L]),


    ### rect - line
    'on_rl': lambda p, f, R1, L2: p['on_rl'][R1,L2] == And(
                                        f['y_start'][L2] == f['y_end'][L2], # we only consider horizontal line
                                        f['bottom'][R1] == f['y_start'][L2],
                                        f['left_side'][R1] >= f['x_start'][L2], 
                                        f['right_side'][R1] <= f['x_end'][L2]),

    ### rect - rect
    'samePlace_rr': lambda p, f, R1, R2: p['samePlace_rr'][R1,R2] == False if R1 == R2 else 
        p['samePlace_rr'][R1,R2] == And(f['bottom'][R1] == f['bottom'][R2], 
                                        f['top'][R1] == f['top'][R2],
                                        f['left_side'][R1] == f['left_side'][R2], 
                                        f['right_side'][R1] == f['right_side'][R2]),
    
    'properPart_rr': lambda p, f, R1, R2: p['properPart_rr'][R1,R2] == False if R1 == R2 else 
    p['properPart_rr'][R1,R2] == And(
        f['left_side'][R1] >= f['left_side'][R2],    # R1's left side ≥ R2's left side
        f['bottom'][R1] >= f['bottom'][R2],          # R1's bottom ≥ R2's bottom
        f['right_side'][R1] <= f['right_side'][R2],  # R1's right side ≤ R2's right side
        f['top'][R1] <= f['top'][R2],                # R1's top ≤ R2's top
        (f['right_side'][R1] - f['left_side'][R1]) <= (f['right_side'][R2] - f['left_side'][R2]),  # Width1 ≤ Width2
        (f['top'][R1] - f['bottom'][R1]) <= (f['top'][R2] - f['bottom'][R2]),                      # Height1 ≤ Height2
        Or(
            (f['right_side'][R1] - f['left_side'][R1]) < (f['right_side'][R2] - f['left_side'][R2]),  # Width1 < Width2
            (f['top'][R1] - f['bottom'][R1]) < (f['top'][R2] - f['bottom'][R2])                       # Height1 < Height2
        )
    ),

    'left_rr': lambda p, f, R1, R2: p['left_rr'][R1,R2] == False if R1 == R2 else
    p['left_rr'][R1,R2] == And(
        f['right_side'][R1] <= f['left_side'][R2],    # R1's right side ≤ R2's left side
        f['top'][R1] > f['bottom'][R2],               # R1's top > R2's bottom
        f['bottom'][R1] < f['top'][R2]                # R1's bottom < R2's top
    ),

    'right_rr': lambda p, f, R1, R2: p['right_rr'][R1,R2] == False if R1 == R2 else
    p['right_rr'][R1,R2] == And(
        f['left_side'][R1] >= f['right_side'][R2],    # R1's left side ≥ R2's right side
        f['top'][R1] > f['bottom'][R2],               # R1's top > R2's bottom
        f['bottom'][R1] < f['top'][R2]                # R1's bottom < R2's top
    ),

    'overlap_rr': lambda p, f, R1, R2: p['overlap_rr'][R1,R2] == False if R1 == R2 else 
    p['overlap_rr'][R1,R2] == And(
        f['left_side'][R1] < f['right_side'][R2],    # R1's left side < R2's right side
        f['bottom'][R1] < f['top'][R2],              # R1's bottom < R2's top
        f['right_side'][R1] > f['left_side'][R2],    # R1's right side > R2's left side
        f['top'][R1] > f['bottom'][R2]               # R1's top > R2's bottom
    ),

    'ntpp_rr': lambda p, f, R1, R2: p['ntpp_rr'][R1,R2] == False if R1 == R2 else 
    p['ntpp_rr'][R1,R2] == And(
        f['left_side'][R1] > f['left_side'][R2],    # R1's left side > R2's left side
        f['bottom'][R1] > f['bottom'][R2],          # R1's bottom > R2's bottom
        f['right_side'][R1] < f['right_side'][R2],  # R1's right side < R2's right side
        f['top'][R1] < f['top'][R2]                 # R1's top < R2's top
    ),

    'adjacent_rr': lambda p, f, R1, R2: p['adjacent_rr'][R1,R2] == False if R1 == R2 else 
    p['adjacent_rr'][R1,R2] == Or(
        And(f['right_side'][R1] == f['left_side'][R2],    
            f['top'][R1] > f['bottom'][R2],               
            f['bottom'][R1] < f['top'][R2] ),       
        And(f['left_side'][R1] == f['right_side'][R2],    
            f['top'][R1] > f['bottom'][R2],              
            f['bottom'][R1] < f['top'][R2])                
    ),

    ### point - rect
    'in_pr': lambda p, f, P1, R2: p['in_pr'][P1,R2] == And(
        f['x'][P1] > f['left_side'][R2],    # Point's x-coordinate > rectangle's left side
        f['y'][P1] > f['bottom'][R2],       # Point's y-coordinate > rectangle's bottom
        f['x'][P1] < f['right_side'][R2],   # Point's x-coordinate < rectangle's right side
        f['y'][P1] < f['top'][R2]           # Point's y-coordinate < rectangle's top
    ),

    
    ### point - line
    'on_pl': lambda p, f, P1, L2: p['on_pl'][P1,L2] == And(
        # Cross product equals 0 (point is on the infinite line)
        (f['x'][P1] - f['x_start'][L2]) * (f['y_end'][L2] - f['y_start'][L2]) - 
        (f['y'][P1] - f['y_start'][L2]) * (f['x_end'][L2] - f['x_start'][L2]) == 0,
        
        # Point is within bounds of the segment
        f['x'][P1] >= If(f['x_start'][L2] <= f['x_end'][L2], f['x_start'][L2], f['x_end'][L2]),
        f['x'][P1] <= If(f['x_start'][L2] >= f['x_end'][L2], f['x_start'][L2], f['x_end'][L2]),
        f['y'][P1] >= If(f['y_start'][L2] <= f['y_end'][L2], f['y_start'][L2], f['y_end'][L2]),
        f['y'][P1] <= If(f['y_start'][L2] >= f['y_end'][L2], f['y_start'][L2], f['y_end'][L2])),
    }

    BUILTIN_COMPOUND_PRED_DEFS = {
    ### point
        'leftmost_p': """ 
    leftmost_p(P1):- #count{P2 : left_pp(P2,P1)}=0, point(P1).
    :- #count{P2 : left_pp(P2,P1)}!=0, leftmost_p(P1). 
    """,
        'rightmost_p': """    
    rightmost_p(P1):- #count{P2 : right_pp(P2,P1)}=0, point(P1).
    :- #count{P2 : right_pp(P2,P1)}!=0, rightmost_p(P1). 
    """,
        'uppermost_p': """    
    uppermost_p(P1):- #count{P2 : above_pp(P2,P1)}=0, point(P1).
    :- #count{P2 : above_pp(P2,P1)}!=0, uppermost_p(P1).
    """,
        'lowermost_p': """    
    lowermost_p(P1):- #count{P2 : below_pp(P2,P1)}=0, point(P1).
    :- #count{P2 : below_pp(P2,P1)}!=0, lowermost_p(P1).
    """
    }
    # derived class attributes from BUILTIN
    BUILTIN_BASIC_PREDS = set(BUILTIN_BASIC_PRED_DEFS.keys())
    BUILTIN_COMPOUND_PREDS = set(BUILTIN_COMPOUND_PRED_DEFS.keys())
    BUILTIN_PREDS = BUILTIN_BASIC_PREDS | BUILTIN_COMPOUND_PREDS
    BUILTIN_ALL_GEO_ABBR = ''.join(set(BUILTIN_LETTER2GEO.keys()))
    BUILTIN_GEO_SORTS = set(BUILTIN_LETTER2GEO.values())


    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialize()
        return cls._instance
    
    def reset(self):
        """Reset all state for a new problem."""
        self._initialize()  # Re-run initialization
    
    def _initialize(self):
        self.preds_basic = set()
        self.preds_compound = set()
        self.objs = {}
        self.xlim = 10
        self.ylim = 10
        # derived attributes
        self.geo_sorts = set() 
        self.herbrand_base = {}
        

    def compute_derived_attributes(self): 
        # collect all the geometric sorts that are used in the program
        for geo_sort in self.objs.keys():
            self.geo_sorts.add(geo_sort)
        # compute the Herbrand Base of the theory
        for typedPred in self.preds_basic:
            pred_type_abbr = typedPred.split('_')[-1]
            self.herbrand_base[typedPred] = set()
            pred_type = [self.BUILTIN_LETTER2GEO[abbr] for abbr in pred_type_abbr]
            seq_of_sets_of_poss_objs = [self.objs[geo_sort] for geo_sort in pred_type]  # list of list of objs of a certain sort
            #print(seq_of_sets_of_poss_objs)   # e.g., [{'a', 'b'}, {'price'}]
            for seq_ground_args in product(*seq_of_sets_of_poss_objs):
                if len(seq_of_sets_of_poss_objs) == 1:     # singleton tuple are in fact encoded as string objects (to avoid the ',' in (a,) singleton tuple)
                    self.herbrand_base[typedPred].add(str(seq_ground_args[0])) # removes the ',' in (a,) singleton tuple and make it a str
                else:
                    self.herbrand_base[typedPred].add(seq_ground_args)

            
        # if DEBUG: 
        #     print(" ########   Spatial theory initialized with : ###########")
        #     print("Objects are : ", self.objs)
        #     print("Basic preds are : ", self.preds_basic)
        #     print("Compound preds are : ", self.preds_compound)
        #     print("Herbrand base is : ", self.herbrand_base)
        #     print(" ##############   End Spatial theory ###########")

            
    def set_space_limits(self, xlim, ylim):
        self.xlim = xlim
        self.ylim = ylim
        
    def add_predicate(self, typedPred):
        if typedPred in SpatialTheory.BUILTIN_BASIC_PREDS:
            self.preds_basic.add(typedPred)
        elif typedPred in SpatialTheory.BUILTIN_COMPOUND_PREDS:
            self.preds_compound.add(typedPred)
        return False
        
    def add_object(self, geo_sort_info, obj):
        geo_sort = SpatialTheory.BUILTIN_LETTER2GEO[geo_sort_info] if len(geo_sort_info) == 1 else geo_sort_info 
        # print("objs is:")
        # print(self.objs)
        # print("I will add")
        # print(geo_sort)
        # print(obj)
        self.objs.setdefault(geo_sort,set()).add(obj)   
        
        


# s = SpatialTheory()
# for rel_def in s.BUILTIN_BASIC_PRED_DEFS.keys():
#     print(rel_def)
 