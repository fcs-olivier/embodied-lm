point(green; blue; white; purple; yellow).

on_pl(green, shelf).
on_pl(blue, shelf).
on_pl(white, shelf).
on_pl(purple, shelf).
on_pl(yellow, shelf).

:- samePlace_pp(_, _).

% The blue book is to the right of the yellow book.
right_pp(blue, yellow).

% The white book is to the left of the yellow book.
left_pp(white, yellow).

% The blue book is the second from the right.
:- not #count{X : right_pp(X, blue)} = 1.

% The purple book is the second from the left.
:- not #count{X : left_pp(X, purple)} = 1.
 
answer(a):- #count{X : left_pp(X, green)} = 1.
answer(b):- #count{X : left_pp(X, blue)} = 1.
answer(c):- #count{X : left_pp(X, white)} = 1.
answer(d):- #count{X : left_pp(X, purple)} = 1.
answer(e):- #count{X : left_pp(X, yellow)} = 1.

#show answer/1.