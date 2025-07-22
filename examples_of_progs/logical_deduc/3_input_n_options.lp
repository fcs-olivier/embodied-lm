point(watermelons; plums; apples; peaches; kiwis).

on_pl(F,stand) :- point(F).
:- samePlace_pp(_,_).

% The apples are less expensive than the peaches
left_pp(apples, peaches).

% The plums are the cheapest
leftmost_p(plums).

% The kiwis are the second-cheapest
:- not #count{F : left_pp(F, kiwis)} = 1.

% The watermelons are more expensive than the peaches
right_pp(watermelons, peaches).
 
% Answer options modeling
answer(a):- rightmost_p(watermelons).
answer(b):- rightmost_p(plums).
answer(c):- rightmost_p(apples).
answer(d):- rightmost_p(peaches).
answer(e):- rightmost_p(kiwis).

#show answer/1.