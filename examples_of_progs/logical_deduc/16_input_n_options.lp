point(watermelons; oranges; loquats; plums; kiwis).  % Declare the objects and their geometric sort
on_pl(F, stand) :- point(F).  % All fruits are on the line 'fruit stand'
:- samePlace_pp(_, _).  % Ensure no two fruits are at the same place

left_pp(plums, kiwis).  % Plums are less expensive than kiwis
right_pp(plums, watermelons).  % Plums are more expensive than watermelons
right_pp(loquats, kiwis).  % Loquats are more expensive than kiwis
rightmost_p(oranges).  % Oranges are the most expensive
 
answer(a):- #count{X : left_pp(X, watermelons)} = 1.  % A) The watermelons are the second-cheapest.
answer(b):- #count{X : left_pp(X, oranges)} = 1.  % B) The oranges are the second-cheapest.
answer(c):- #count{X : left_pp(X, loquats)} = 1.  % C) The loquats are the second-cheapest.
answer(d):- #count{X : left_pp(X, plums)} = 1.  % D) The plums are the second-cheapest.
answer(e):- #count{X : left_pp(X, kiwis)} = 1.  % E) The kiwis are the second-cheapest.

#show answer/1.