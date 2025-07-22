point(station_wagon; sedan; tractor; motorcycle; limousine). % Declare the objects and their geometric sort

on_pl(V, car_show) :- point(V). % Align all the vehicle objects on the line 'car_show'

:- samePlace_pp(_, _). % Disallow any vehicles to be at the same place

% Tractor is newer than motorcycle
right_pp(tractor, motorcycle).

% Motorcycle is newer than sedan
right_pp(motorcycle, sedan).

% Limousine is the oldest
leftmost_p(limousine).

% Station wagon is the newest
rightmost_p(station_wagon).
 
answer(a) :- leftmost_p(station_wagon). % A) The station wagon is the oldest.
answer(b) :- leftmost_p(sedan). % B) The sedan is the oldest.
answer(c) :- leftmost_p(tractor). % C) The tractor is the oldest.
answer(d) :- leftmost_p(motorcycle). % D) The motorcycle is the oldest.
answer(e) :- leftmost_p(limousine). % E) The limousine is the oldest.

#show answer/1.