from z3 import And 



point_point = {
    'left_pp': lambda p, f, P1, P2: p['left_pp'][P1,P2] == False if P1 == P2 else 
                                    p['left_pp'][P1,P2] == (f['x'][P1] < f['x'][P2]),
    
    'right_pp': lambda p, f, P1, P2: p['right_pp'][P1,P2] == False if P1 == P2 else 
                                         p['right_pp'][P1,P2] == (f['x'][P1] > f['x'][P2]),
    
    'left_aligned_pp': lambda p, f, P1, P2: p['left_aligned_pp'][P1,P2] == False if P1 == P2 else 
        p['left_aligned_pp'][P1,P2] == And(f['x'][P1] < f['x'][P2],f['y'][P1] == f['y'][P2]),
    
    'right_aligned_pp': lambda p, f, P1, P2: p['right_aligned_pp'][P1,P2] == False if P1 == P2 else 
        p['right_aligned_pp'][P1,P2] == And(f['x'][P1] > f['x'][P2],f['y'][P1] == f['y'][P2]),

    'samePlace_pp': lambda p, f, P1, P2: p['samePlace_pp'][P1,P2] == False if P1 == P2 else 
        p['samePlace_pp'][P1,P2] == And(f['x'][P1] == f['x'][P2], f['y'][P1] == f['y'][P2]),
    
    'horizontally_aligned_pp': lambda p, f, P1, P2: p['horizontally_aligned_pp'][P1,P2] == False if P1 == P2 else
           p['horizontally_aligned_pp'][P1,P2] == f['y'][P1] == f['y'][P2]
    
    }