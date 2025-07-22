point(watermelon; apple; mango; pear; cantaloupe).

on_pl(P,price_line) :- point(P).

% The watermelons are more expensive than the cantaloupes
right_pp(watermelon, cantaloupe).

% The mangoes are less expensive than the pears
left_pp(mango, pear).

% The apples are the second-cheapest
:- not #count{X : left_pp(X, apple)} = 1.

% The watermelons are less expensive than the mangoes
left_pp(watermelon, mango).

:- samePlace_pp(_, _).
 
answer(a):- leftmost_p(watermelon).
answer(b):- leftmost_p(apple).
answer(c):- leftmost_p(mango).
answer(d):- leftmost_p(pear).
answer(e):- leftmost_p(cantaloupe).

#show answer/1.