% Declare the objects and their geometric sort
point(owl; crow; raven; robin; cardinal).

% Align all the point objects on the line 'branch'
on_pl(P, branch) :- point(P).

% Disallow any points to be at the same place
:- samePlace_pp(_, _).

% The raven is to the right of the owl
right_pp(raven, owl).

% The raven is the second from the left
:- not #count{X : left_pp(X, raven)} = 1.

% The robin is to the left of the crow
left_pp(robin, crow).

% The robin is the second from the right
:- not #count{X : right_pp(X, robin)} = 1.
 
answer(a):- #count{X : left_pp(X, owl)} = 1.
answer(b):- #count{X : left_pp(X, crow)} = 1.
answer(c):- #count{X : left_pp(X, raven)} = 1.
answer(d):- #count{X : left_pp(X, robin)} = 1.
answer(e):- #count{X : left_pp(X, cardinal)} = 1.

#show answer/1.