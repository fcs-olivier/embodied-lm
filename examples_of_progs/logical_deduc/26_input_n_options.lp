
% Declare the objects and their geometric sort
point(amy; dan; mya; eli; mel).

% Aligned all the point objects on the line 'tournament'
on_pl(P, tournament) :- point(P).

% Disallow any points to be at the same place
:- samePlace_pp(_, _).

% Mya finished first
leftmost_p(mya).

% Dan finished last
rightmost_p(dan).

% Amy finished above Mel
left_pp(amy, mel).

% Amy finished below Eli
right_pp(amy, eli).
 

% Generate rules for each answer option
answer(a) :- leftmost_p(amy).
answer(b) :- leftmost_p(dan).
answer(c) :- leftmost_p(mya).
answer(d) :- leftmost_p(eli).
answer(e) :- leftmost_p(mel).

% Show only the answer predicate in the output
#show answer/1.