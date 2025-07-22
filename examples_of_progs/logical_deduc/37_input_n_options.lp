point(joe; ana; amy; mya; eve).

% Align all golfers' result placements on a line representing the tournament ranking from left (1st place) to right (last place)
on_pl(P, ranking) :- point(P).

% Joe finished last
rightmost_p(joe).

% Ana finished second
:- not #count{X : left_pp(X, ana)} = 1.

% Mya finished second-to-last
:- not #count{X : right_pp(X, mya)} = 1.

% Eve finished below Amy, meaning Eve is to the right of Amy
right_pp(eve, amy).

% Disallow any two golfers from sharing the same position
:- samePlace_pp(_, _).
 
answer(a) :- leftmost_p(joe).
answer(b) :- leftmost_p(ana).
answer(c) :- leftmost_p(amy).
answer(d) :- leftmost_p(mya).
answer(e) :- leftmost_p(eve).

#show answer/1.