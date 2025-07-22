point(green; orange; gray; yellow; purple).
on_pl(P, shelf) :- point(P).
:- samePlace_pp(_, _).

rightmost_p(green).

right_pp(gray, orange).

left_pp(purple, yellow).

right_pp(purple, gray).
 
answer(a):- #count{X : left_pp(X, green)} = 1.
answer(b):- #count{X : left_pp(X, orange)} = 1.
answer(c):- #count{X : left_pp(X, gray)} = 1.
answer(d):- #count{X : left_pp(X, yellow)} = 1.
answer(e):- #count{X : left_pp(X, purple)} = 1.

#show answer/1.