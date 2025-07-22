% Declare the objects and their geometric sort
point(cantaloupe; kiwi; orange; mango; peach).

% All fruit objects are aligned on a hypothetical line representing the price order
on_pl(P, price_order) :- point(P).

% Enforce no two fruits have the same price point
:- samePlace_pp(_, _).

% Kiwis are less expensive than mangoes
left_pp(kiwi, mango).

% Peaches are less expensive than oranges
left_pp(peach, orange).

% Oranges are the second-most expensive (one fruit to its right)
:- not #count{X : right_pp(X, orange)} = 1.

% Mangoes are the second-cheapest (one fruit to its left)
:- not #count{X : left_pp(X, mango)} = 1.
 
% Answer options for the question
answer(a) :- #count{X : left_pp(X, cantaloupe)} = 1.
answer(b) :- #count{X : left_pp(X, kiwi)} = 1.
answer(c) :- #count{X : left_pp(X, orange)} = 1.
answer(d) :- #count{X : left_pp(X, mango)} = 1.
answer(e) :- #count{X : left_pp(X, peach)} = 1.

% Show only the answer predicate in the output
#show answer/1.