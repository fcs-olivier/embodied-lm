point(cardinal; crow; falcon; robin; blue_jay). 

% Align all the point bird objects on the line 'branch'
on_pl(P, branch) :- point(P).  

% Disallow any points to be at the same place
:- samePlace_pp(_, _).

% The robin is to the right of the cardinal
right_pp(robin, cardinal).

% The cardinal is to the right of the blue jay
right_pp(cardinal, blue_jay).

% The blue jay is the second from the left
:- not #count{X : left_pp(X, blue_jay)} = 1.

% The crow is the rightmost
rightmost_p(crow).
 
answer(a):- leftmost_p(cardinal).
answer(b):- leftmost_p(crow).
answer(c):- leftmost_p(falcon).
answer(d):- leftmost_p(robin).
answer(e):- leftmost_p(blue_jay).

#show answer/1.