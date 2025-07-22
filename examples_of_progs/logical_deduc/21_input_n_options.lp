point(truck; motorcycle; limousine; station_wagon; sedan).

% All vehicles are aligned on the source-path-goal line to reflect an order based on 'newer' or 'older'
on_pl(V, vehicle_line) :- point(V).

% Ensure no two vehicles share the same position
:- samePlace_pp(_, _).

% The limousine is older than the truck
left_pp(limousine, truck).

% The sedan is newer than the motorcycle
right_pp(sedan, motorcycle).

% The station wagon is the oldest
leftmost_p(station_wagon).

% The limousine is newer than the sedan
right_pp(limousine, sedan).
 
answer(a) :- #count{X : left_pp(X, truck)} = 1.
answer(b) :- #count{X : left_pp(X, motorcycle)} = 1.
answer(c) :- #count{X : left_pp(X, limousine)} = 1.
answer(d) :- #count{X : left_pp(X, station_wagon)} = 1.
answer(e) :- #count{X : left_pp(X, sedan)} = 1.

#show answer/1.