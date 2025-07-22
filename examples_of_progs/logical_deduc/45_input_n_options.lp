point(cardinal; robin; blue_jay; quail; raven).
on_pl(P, branch) :- point(P).
:- samePlace_pp(_, _).

% The robin is to the right of the raven
right_pp(robin, raven).

% The cardinal is the leftmost
leftmost_p(cardinal).

% The raven is to the right of the blue jay
right_pp(raven, blue_jay).

% The blue jay is the third from the left
:- not #count{X : left_pp(X, blue_jay)} = 2.
 
answer(a):- #count{X : right_pp(X, cardinal)} = 1.
answer(b):- #count{X : right_pp(X, robin)} = 1.
answer(c):- #count{X : right_pp(X, blue_jay)} = 1.
answer(d):- #count{X : right_pp(X, quail)} = 1.
answer(e):- #count{X : right_pp(X, raven)} = 1.

#show answer/1.