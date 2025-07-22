point(apple; mango; orange; plum; pear).  % Declare the objects and their geometric sort

on_pl(F, price_line) :- point(F).  % Align all fruit objects on a conceptual line based on their price
:- samePlace_pp(_, _).  % Disallow any points to be at the same place

% Define the relative prices using left and right predicates
right_pp(orange, mango).  % Oranges are more expensive than mangoes

leftmost_p(plum).  % Plums are the cheapest

left_pp(apple, mango).  % Apples are less expensive than mangoes

right_pp(pear, orange).  % Pears are more expensive than oranges
 
answer(a) :- leftmost_p(apple).  % A) The apples are the cheapest.

answer(b) :- leftmost_p(mango).  % B) The mangoes are the cheapest.

answer(c) :- leftmost_p(orange).  % C) The oranges are the cheapest.

answer(d) :- leftmost_p(plum).  % D) The plums are the cheapest.

answer(e) :- leftmost_p(pear).  % E) The pears are the cheapest.

#show answer/1.