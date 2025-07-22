point(hawk; raven; robin; hummingbird; crow).  % Declare the objects and their geometric sort
on_pl(B, branch) :- point(B).  % Align all the point bird objects on the line 'branch'

% Define positions based on the narrative description
leftmost_p(robin).  % The robin is the leftmost
:- not #count{X : left_pp(X, raven)} = 1.  % The raven is the second from the left
:- not #count{X : right_pp(X, hawk)} = 1.  % The hawk is the second from the right
:- not #count{X : left_pp(X, crow)} = 2.  % The crow is the third from the left

:- samePlace_pp(_, _).  % Disallow any points to be at the same place
 
answer(a) :- #count{X : right_pp(X, hawk)} = 1.  % A) The hawk is the second from the right.
answer(b) :- #count{X : right_pp(X, raven)} = 1.  % B) The raven is the second from the right.
answer(c) :- #count{X : right_pp(X, robin)} = 1.  % C) The robin is the second from the right.
answer(d) :- #count{X : right_pp(X, hummingbird)} = 1.  % D) The hummingbird is the second from the right.
answer(e) :- #count{X : right_pp(X, crow)} = 1.  % E) The crow is the second from the right.

#show answer/1.