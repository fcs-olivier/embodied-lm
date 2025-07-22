point(mango; kiwi; plum; pear; watermelon).  % Declare the objects and their geometric sort
on_pl(P, price_line) :- point(P).  % Align all the point fruit objects on the line 'price_line'
:- samePlace_pp(_, _).  % Disallow any points to be at the same place

% The kiwis are less expensive than the plums
left_pp(kiwi, plum).

% The pears are the third-most expensive
:- not #count{X : left_pp(pear, X)} = 2.

% The kiwis are the second-cheapest
:- not #count{X : left_pp(X, kiwi)} = 1.

% The watermelons are the most expensive
rightmost_p(watermelon).
 
answer(a) :- #count{X : left_pp(mango, X)} = 2.  % A) The mangoes are the third-most expensive.
answer(b) :- #count{X : left_pp(kiwi, X)} = 2.  % B) The kiwis are the third-most expensive.
answer(c) :- #count{X : left_pp(plum, X)} = 2.  % C) The plums are the third-most expensive.
answer(d) :- #count{X : left_pp(pear, X)} = 2.  % D) The pears are the third-most expensive.
answer(e) :- #count{X : left_pp(watermelon, X)} = 2.  % E) The watermelons are the third-most expensive.

#show answer/1.