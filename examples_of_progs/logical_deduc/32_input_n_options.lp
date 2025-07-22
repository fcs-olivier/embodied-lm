% Declare the golfers as points
point(rob; eve; eli; amy; dan).

% Align all the point golfer objects on the line 'tournament'
on_pl(P, tournament) :- point(P).

% Disallow any points to be at the same place
:- samePlace_pp(_, _).

% Dan finished second, so there must be one person to the left of him
:- not #count{X : left_pp(X, dan)} = 1.

% Amy finished below Eve, which implies Amy is to the right of Eve
right_pp(amy, eve).

% Dan finished above Eve, which implies Dan is to the left of Eve
left_pp(dan, eve).

% Amy finished above Eli, which implies Amy is to the left of Eli
left_pp(amy, eli).
 
% A) Rob finished third.
answer(a) :- #count{X : left_pp(X, rob)} = 2.

% B) Eve finished third.
answer(b) :- #count{X : left_pp(X, eve)} = 2.

% C) Eli finished third.
answer(c) :- #count{X : left_pp(X, eli)} = 2.

% D) Amy finished third.
answer(d) :- #count{X : left_pp(X, amy)} = 2.

% E) Dan finished third.
answer(e) :- #count{X : left_pp(X, dan)} = 2.

#show answer/1.