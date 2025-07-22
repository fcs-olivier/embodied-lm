point(gray; red; yellow; blue; orange).  % Declare the objects and their geometric sort
on_pl(P, shelf) :- point(P).  % All book objects are aligned on the line 'shelf'
:- samePlace_pp(_, _).  % Disallow any points to be at the same place

% The gray book is to the right of the yellow book
right_pp(gray, yellow).

% The orange book is to the right of the red book
right_pp(orange, red).

% The blue book is the rightmost
rightmost_p(blue).

% The gray book is to the left of the red book
left_pp(gray, red).
 
answer(a) :- leftmost_p(gray).
answer(b) :- leftmost_p(red).
answer(c) :- leftmost_p(yellow).
answer(d) :- leftmost_p(blue).
answer(e) :- leftmost_p(orange).

#show answer/1.