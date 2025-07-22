point(blue; purple; yellow; black; green).
on_pl(P, shelf) :- point(P).
:- samePlace_pp(_, _).

% The purple book is the third from the left
:- not #count{X : left_pp(X, purple)} = 2.

% The yellow book is to the left of the black book
left_pp(yellow, black).

% The green book is to the left of the purple book
left_pp(green, purple).

% The blue book is to the left of the green book
left_pp(blue, green).
 
answer(a) :- #count{X : right_pp(X, blue)} = 1.
answer(b) :- #count{X : right_pp(X, purple)} = 1.
answer(c) :- #count{X : right_pp(X, yellow)} = 1.
answer(d) :- #count{X : right_pp(X, black)} = 1.
answer(e) :- #count{X : right_pp(X, green)} = 1.

#show answer/1.