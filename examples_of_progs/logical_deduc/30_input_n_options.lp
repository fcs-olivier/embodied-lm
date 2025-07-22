point(watermelon; apple; kiwi; cantaloupe; mango).  % Declare the objects and their geometric sort

on_pl(P, price_line) :- point(P).  % Align all fruit objects on the line 'price_line'

:- samePlace_pp(_, _).  % Disallow any points to be at the same place

% The cantaloupes are the second-cheapest
:- not #count{X : left_pp(X, cantaloupe)} = 1.

% The mangoes are more expensive than the watermelons
right_pp(mango, watermelon).

% The kiwis are less expensive than the apples
left_pp(kiwi, apple).

% The kiwis are more expensive than the mangoes
right_pp(kiwi, mango).
 
answer(a) :- leftmost_p(watermelon).  % A) The watermelons are the cheapest.
answer(b) :- leftmost_p(apple).  % B) The apples are the cheapest.
answer(c) :- leftmost_p(kiwi).  % C) The kiwis are the cheapest.
answer(d) :- leftmost_p(cantaloupe).  % D) The cantaloupes are the cheapest.
answer(e) :- leftmost_p(mango).  % E) The mangoes are the cheapest.

#show answer/1.