point(pears; mangoes; kiwis; oranges; peaches).  % Declare the objects and their geometric sort
on_pl(F, price_line) :- point(F).  % Align all the point objects on the line 'price_line'
:- samePlace_pp(_, _).  % Disallow any points to be at the same place

% The peaches are more expensive than the mangoes
right_pp(peaches, mangoes).

% The oranges are more expensive than the kiwis
right_pp(oranges, kiwis).

% The pears are the most expensive
rightmost_p(pears).

% The mangoes are more expensive than the oranges
right_pp(mangoes, oranges).
 
answer(a):- #count{X : left_pp(X, pears)} = 1.  % A) The pears are the second-cheapest.
answer(b):- #count{X : left_pp(X, mangoes)} = 1.  % B) The mangoes are the second-cheapest.
answer(c):- #count{X : left_pp(X, kiwis)} = 1.  % C) The kiwis are the second-cheapest.
answer(d):- #count{X : left_pp(X, oranges)} = 1.  % D) The oranges are the second-cheapest.
answer(e):- #count{X : left_pp(X, peaches)} = 1.  % E) The peaches are the second-cheapest.

#show answer/1.