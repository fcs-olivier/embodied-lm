point(yellow; green; gray; blue; orange). % Declare the objects and their geometric sort

on_pl(P, shelf) :- point(P). % Align all point book objects on the line 'shelf'

:- samePlace_pp(_, _). % Disallow any points to be at the same place

left_pp(gray, green). % The gray book is to the left of the green book

:- not #count{X : right_pp(X, gray)} = 1. % The gray book is the second from the right

left_pp(orange, yellow). % The yellow book is to the right of the orange book

:- not #count{X : left_pp(X, blue)} = 1. % The blue book is the second from the left
 
answer(a) :- rightmost_p(yellow).  % A) The yellow book is the rightmost.
answer(b) :- rightmost_p(green).   % B) The green book is the rightmost.
answer(c) :- rightmost_p(gray).    % C) The gray book is the rightmost.
answer(d) :- rightmost_p(blue).    % D) The blue book is the rightmost.
answer(e) :- rightmost_p(orange).  % E) The orange book is the rightmost.

#show answer/1.