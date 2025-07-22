point(blue_jay; robin; cardinal; hawk; falcon).  
on_pl(P, branch) :- point(P).
:- samePlace_pp(_, _).

rightmost_p(blue_jay).

right_pp(robin, falcon).

left_pp(cardinal, hawk).

right_pp(falcon, hawk).
 
answer(a) :- rightmost_p(blue_jay).
answer(b) :- rightmost_p(robin).
answer(c) :- rightmost_p(cardinal).
answer(d) :- rightmost_p(hawk).
answer(e) :- rightmost_p(falcon).

#show answer/1.