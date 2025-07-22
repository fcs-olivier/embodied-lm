point(cardinal; robin; blue_jay; quail; raven).  % Declare the objects and their geometric sort
on_pl(B, branch) :- point(B).  % Align all the point bird objects on the line 'branch'
:- samePlace_pp(_, _).   % Disallow any points to be at the same place

% The robin is to the right of the raven
right_pp(robin, raven).

% The cardinal is the leftmost
leftmost_p(cardinal).

% The raven is to the right of the blue jay
right_pp(raven, blue_jay).

% The blue jay is the third from the left
:- not #count{Y : left_pp(Y, blue_jay)} = 2.
 
answer(a):- #count{X : left_pp(X, cardinal)} = 1.  % A) The cardinal is the second from the left.
answer(b):- #count{X : left_pp(X, robin)} = 1.  % B) The robin is the second from the left.
answer(c):- #count{X : left_pp(X, blue_jay)} = 1.  % C) The blue jay is the second from the left.
answer(d):- #count{X : left_pp(X, quail)} = 1.  % D) The quail is the second from the left.
answer(e):- #count{X : left_pp(X, raven)} = 1.  % E) The raven is the second from the left.

#show answer/1.