% Declare the objects and their geometric sort
point(mango; kiwi; watermelon; orange; apple).

% Align all the point fruit objects on the line 'price_line'
on_pl(F, price_line) :- point(F).

% Disallow any points to be at the same place
:- samePlace_pp(_,_).

% The oranges are the cheapest
leftmost_p(orange).

% The kiwis are less expensive than the mangoes
left_pp(kiwi, mango).

% The watermelons are more expensive than the apples
right_pp(watermelon, apple).

% The watermelons are less expensive than the kiwis
left_pp(watermelon, kiwi).
 
% Extend the existing program with rules that model each answer option

% A) The mangoes are the most expensive
answer(a):- rightmost_p(mango).

% B) The kiwis are the most expensive
answer(b):- rightmost_p(kiwi).

% C) The watermelons are the most expensive
answer(c):- rightmost_p(watermelon).

% D) The oranges are the most expensive
answer(d):- rightmost_p(orange).

% E) The apples are the most expensive
answer(e):- rightmost_p(apple).

#show answer/1.