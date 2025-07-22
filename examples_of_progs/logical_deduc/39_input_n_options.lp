point(green; blue; brown; gray; red).

on_pl(P, shelf) :- point(P).

:- samePlace_pp(_, _).

left_pp(green, brown).
left_pp(gray, blue).
right_pp(green, blue).
leftmost_p(red).
 
answer(a) :- #count{X : left_pp(X, green)} = 2.
answer(b) :- #count{X : left_pp(X, blue)} = 2.
answer(c) :- #count{X : left_pp(X, brown)} = 2.
answer(d) :- #count{X : left_pp(X, gray)} = 2.
answer(e) :- #count{X : left_pp(X, red)} = 2.

#show answer/1.