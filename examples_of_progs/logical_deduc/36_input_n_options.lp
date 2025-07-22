point(dan; amy; eve; ana; mya).  % Declare the objects and their geometric sort for the golfers
on_pl(P,golf_line) :- point(P).  % Aligned all the point golfer objects on the line 'golf_line'

:- samePlace_pp(_,_).   % Disallow any points to be at the same place

% Dan finished above Eve
right_pp(dan, eve).

% Dan finished below Mya
left_pp(dan, mya).

% Amy finished third
:- not #count{X : left_pp(X, amy)} = 2.

% Ana finished second-to-last
:- not #count{X : right_pp(X, ana)} = 1.
 
answer(a):- rightmost_p(dan).   % A) Dan finished last.
answer(b):- rightmost_p(amy).   % B) Amy finished last.
answer(c):- rightmost_p(eve).   % C) Eve finished last.
answer(d):- rightmost_p(ana).   % D) Ana finished last.
answer(e):- rightmost_p(mya).   % E) Mya finished last.

#show answer/1.