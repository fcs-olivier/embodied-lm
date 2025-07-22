point(owl; robin; blue_jay; hawk; hummingbird). % Declare the objects and their geometric sort
on_pl(B, branch) :- point(B). % Align all the point bird objects on the line 'branch'
:- samePlace_pp(_, _). % Disallow any points to be at the same place

% The owl is the second from the right
:- not #count{X : right_pp(X, owl)} = 1.

% The robin is the second from the left
:- not #count{X : left_pp(X, robin)} = 1.

% The robin is to the right of the blue jay
right_pp(robin, blue_jay).

% The hummingbird is to the right of the hawk
right_pp(hummingbird, hawk).
 
answer(a) :- rightmost_p(owl). % A) The owl is the rightmost.
answer(b) :- rightmost_p(robin). % B) The robin is the rightmost.
answer(c) :- rightmost_p(blue_jay). % C) The blue jay is the rightmost.
answer(d) :- rightmost_p(hawk). % D) The hawk is the rightmost.
answer(e) :- rightmost_p(hummingbird). % E) The hummingbird is the rightmost.

#show answer/1.