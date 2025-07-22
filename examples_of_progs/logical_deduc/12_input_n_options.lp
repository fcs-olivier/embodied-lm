point(eve; rob; ana; eli; mya).

% Align all point golfer objects on the line 'tournament_order'
on_pl(P, tournament_order) :- point(P).

% Disallow any points to be at the same place
:- samePlace_pp(_, _).

% Logical constraints derived from the narrative:

% Eve finished first
leftmost_p(eve).

% Rob finished second
:- not #count{X : left_pp(X, rob)} = 1.

% Eli finished below Mya (Eli is to the right of Mya)
right_pp(eli, mya).

% Ana finished below Eli (Ana is to the right of Eli)
right_pp(ana, eli).
 
answer(a):- #count{X : left_pp(X, eve)} = 2. % A) Eve finished third.
answer(b):- #count{X : left_pp(X, rob)} = 2. % B) Rob finished third.
answer(c):- #count{X : left_pp(X, ana)} = 2. % C) Ana finished third.
answer(d):- #count{X : left_pp(X, eli)} = 2. % D) Eli finished third.
answer(e):- #count{X : left_pp(X, mya)} = 2. % E) Mya finished third.

#show answer/1.