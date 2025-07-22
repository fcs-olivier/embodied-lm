point(green; blue; white; purple; yellow).  % Declare the book objects as points

on_pl(P, shelf) :- point(P).  % All books are on the line 'shelf'

% Constraints based on the narrative:

right_pp(blue, yellow).  % The blue book is to the right of the yellow book
left_pp(white, yellow).  % The white book is to the left of the yellow book

% Blue book is the second from the right
:- not #count{X : right_pp(X, blue)} = 1.

% Purple book is the second from the left
:- not #count{X : left_pp(X, purple)} = 1.

:- samePlace_pp(_, _).  % Ensure no two books are at the same place
 
answer(a) :- leftmost_p(green).  % A) The green book is the leftmost.
answer(b) :- leftmost_p(blue).   % B) The blue book is the leftmost.
answer(c) :- leftmost_p(white).  % C) The white book is the leftmost.
answer(d) :- leftmost_p(purple). % D) The purple book is the leftmost.
answer(e) :- leftmost_p(yellow). % E) The yellow book is the leftmost.

#show answer/1.