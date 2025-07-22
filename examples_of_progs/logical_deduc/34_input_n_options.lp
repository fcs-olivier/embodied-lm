
% Objects Declaration
point(blue_jay; robin; cardinal; hawk; falcon).

% Objects aligned on the line 'branch'
on_pl(P, branch) :- point(P).

% Disallow any points to be at the same place
:- samePlace_pp(_, _).

% The blue jay is the rightmost
rightmost_p(blue_jay).

% The robin is to the right of the falcon
right_pp(robin, falcon).

% The cardinal is to the left of the hawk
left_pp(cardinal, hawk).

% The falcon is to the right of the hawk
right_pp(falcon, hawk).
 

answer(a) :- #count{X : right_pp(X, blue_jay)}=1.
answer(b) :- #count{X : right_pp(X, robin)}=1.
answer(c) :- #count{X : right_pp(X, cardinal)}=1.
answer(d) :- #count{X : right_pp(X, hawk)}=1.
answer(e) :- #count{X : right_pp(X, falcon)}=1.

#show answer/1.