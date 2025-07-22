% Declare the objects and their geometric sort
point(brown; orange; red; purple; black).

% Align all the point book objects on the line 'shelf'
on_pl(P, shelf) :- point(P).

% Disallow any points to be at the same place
:- samePlace_pp(_, _).

% The purple book is to the left of the black book
left_pp(purple, black).

% The red book is to the right of the brown book
right_pp(red, brown).

% The orange book is the second from the left
:- not #count{X : left_pp(X, orange)} = 1.

% The black book is the third from the left
:- not #count{X : left_pp(X, black)} = 2.
 
% Model each answer option as an ASP rule
answer(a) :- #count{X : right_pp(X, brown)} = 1. % A) The brown book is the second from the right.
answer(b) :- #count{X : right_pp(X, orange)} = 1. % B) The orange book is the second from the right.
answer(c) :- #count{X : right_pp(X, red)} = 1. % C) The red book is the second from the right.
answer(d) :- #count{X : right_pp(X, purple)} = 1. % D) The purple book is the second from the right.
answer(e) :- #count{X : right_pp(X, black)} = 1. % E) The black book is the second from the right.

#show answer/1.