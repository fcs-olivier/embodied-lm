point(peach; watermelon; pear; apple; cantaloupe).
on_pl(F, fruit_stand) :- point(F).
:- samePlace_pp(_, _).

% Apples are the cheapest
leftmost_p(apple).

% Watermelons are the second-cheapest
:- not #count{X : left_pp(X, watermelon)} = 1.

% Peaches are the most expensive
rightmost_p(peach).

% Pears are less expensive than cantaloupes
left_pp(pear, cantaloupe).
 
answer(a):- rightmost_p(peach).
answer(b):- rightmost_p(watermelon).
answer(c):- rightmost_p(pear).
answer(d):- rightmost_p(apple).
answer(e):- rightmost_p(cantaloupe).

#show answer/1.