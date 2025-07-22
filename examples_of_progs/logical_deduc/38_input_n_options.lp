point(sedan; convertible; station_wagon; bus; motorcycle).

on_pl(V, showroom) :- point(V).

% The bus is the oldest, hence it is the leftmost
leftmost_p(bus).

% The sedan is the second-newest
:- not #count{V : right_pp(V, sedan)} = 1.

% The station wagon is newer than the convertible
right_pp(station_wagon, convertible).

% The sedan is older than the motorcycle
left_pp(sedan, motorcycle).

% Ensure no two vehicles are placed at the same location
:- samePlace_pp(_, _).
 
answer(a):- #count{V : left_pp(V, sedan)} = 1. % A) The sedan is the second-oldest.
answer(b):- #count{V : left_pp(V, convertible)} = 1. % B) The convertible is the second-oldest.
answer(c):- #count{V : left_pp(V, station_wagon)} = 1. % C) The station wagon is the second-oldest.
answer(d):- #count{V : left_pp(V, bus)} = 1. % D) The bus is the second-oldest.
answer(e):- #count{V : left_pp(V, motorcycle)} = 1. % E) The motorcycle is the second-oldest.

#show answer/1.