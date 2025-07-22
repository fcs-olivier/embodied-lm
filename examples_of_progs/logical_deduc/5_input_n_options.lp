point(convertible; sedan; station_wagon; bus; limousine).

on_pl(V, car_show_line) :- point(V).

% Consistency constraint: No two vehicles can occupy the same position
:- samePlace_pp(_, _).

% Interpret "newer" as "to the right"
right_pp(sedan, station_wagon).

% The limousine is the newest
rightmost_p(limousine).

% The bus is the second-newest
:- not #count{V : right_pp(V, bus)} = 1.

% The convertible is the second-oldest
:- not #count{V : left_pp(V, convertible)} = 1.
 
answer(a) :- #count{V : left_pp(V, convertible)} = 1.
answer(b) :- #count{V : left_pp(V, sedan)} = 1.
answer(c) :- #count{V : left_pp(V, station_wagon)} = 1.
answer(d) :- #count{V : left_pp(V, bus)} = 1.
answer(e) :- #count{V : left_pp(V, limousine)} = 1.

#show answer/1.