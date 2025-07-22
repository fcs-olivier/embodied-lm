point(cardinal; crow; falcon; robin; blue_jay).
on_pl(P, branch) :- point(P).
:- samePlace_pp(_, _).

right_pp(robin, cardinal).
right_pp(cardinal, blue_jay).
:- not #count{X : left_pp(X, blue_jay)} = 1.
rightmost_p(crow).
 
answer(a) :- #count{X : left_pp(X, cardinal)} = 1.
answer(b) :- #count{X : left_pp(X, crow)} = 1.
answer(c) :- #count{X : left_pp(X, falcon)} = 1.
answer(d) :- #count{X : left_pp(X, robin)} = 1.
answer(e) :- #count{X : left_pp(X, blue_jay)} = 1.

#show answer/1.