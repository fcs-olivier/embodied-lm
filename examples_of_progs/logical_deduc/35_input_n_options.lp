point(white; orange; yellow; blue; red).  % Declare the objects and their geometric sort.
on_pl(P,shelf) :- point(P).  % Align all the point book objects on the line 'shelf'.
:- samePlace_pp(_, _).  % Disallow any points to be at the same place.

% The yellow book is to the left of the white book.
left_pp(yellow, white).

% The red book is to the right of the blue book.
right_pp(red, blue).

% The yellow book is to the right of the orange book.
right_pp(yellow, orange).

% The blue book is to the right of the white book.
right_pp(blue, white).
 
answer(a):- #count{X : right_pp(white, X)} = 1.  % A) The white book is the second from the right.
answer(b):- #count{X : right_pp(orange, X)} = 1. % B) The orange book is the second from the right.
answer(c):- #count{X : right_pp(yellow, X)} = 1. % C) The yellow book is the second from the right.
answer(d):- #count{X : right_pp(blue, X)} = 1.   % D) The blue book is the second from the right.
answer(e):- #count{X : right_pp(red, X)} = 1.    % E) The red book is the second from the right.

"A) The white book is the second from the right.",
            "B) The orange book is the second from the right.",
            "C) The yellow book is the second from the right.",
            "D) The blue book is the second from the right.",
            "E) The red book is the second from the right."


#show answer/1.

On a shelf, there are five books: a white book, an orange book, a yellow book, a blue book, and a red book. 
The yellow book is to the left of the white book. 
The red book is to the right of the blue book. 
The yellow book is to the right of the orange book. 
The blue book is to the right of the white book.
