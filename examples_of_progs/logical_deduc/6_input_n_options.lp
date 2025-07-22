
% Declare the objects and their geometric sort
point(crow; robin; quail; blue_jay; falcon).

% Align all the point bird objects on the line 'branch'
on_pl(P, branch) :- point(P).

% Disallow any points to be at the same place
:- samePlace_pp(_, _).

% The robin is to the left of the quail
left_pp(robin, quail).

% The falcon is the third from the left
:- not #count{X : left_pp(X, falcon)} = 2.

% The crow is to the left of the falcon
left_pp(crow, falcon).

% The blue jay is the leftmost
leftmost_p(blue_jay).
 

% A) The crow is the third from the left.
answer(a) :- #count{X : left_pp(X, crow)} = 2.

% B) The robin is the third from the left.
answer(b) :- #count{X : left_pp(X, robin)} = 2.

% C) The quail is the third from the left.
answer(c) :- #count{X : left_pp(X, quail)} = 2.

% D) The blue jay is the third from the left.
answer(d) :- #count{X : left_pp(X, blue_jay)} = 2.

% E) The falcon is the third from the left.
answer(e) :- #count{X : left_pp(X, falcon)} = 2.

#show answer/1.