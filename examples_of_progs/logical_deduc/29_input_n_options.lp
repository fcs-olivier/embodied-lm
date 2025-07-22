
point(truck; station_wagon; motorcycle; convertible; hatchback). % Declare the vehicle objects and their geometric sort
on_pl(Vehicle, line) :- point(Vehicle). % Align all the vehicle objects on the line 'show'

% The convertible is newer than the truck
right_pp(convertible, truck).

% The station wagon is newer than the hatchback
right_pp(station_wagon, hatchback).

% The convertible is older than the hatchback
left_pp(convertible, hatchback).

% The station wagon is the second-newest
:- not #count{V : right_pp(V, station_wagon)} = 1. 

% No two vehicles can be in the same position
:- samePlace_pp(_, _).
 
answer(a):- #count{V : right_pp(V, truck)}=1. % A) The truck is the second-newest.
answer(b):- #count{V : right_pp(V, station_wagon)}=1. % B) The station wagon is the second-newest.
answer(c):- #count{V : right_pp(V, motorcycle)}=1. % C) The motorcycle is the second-newest.
answer(d):- #count{V : right_pp(V, convertible)}=1. % D) The convertible is the second-newest.
answer(e):- #count{V : right_pp(V, hatchback)}=1. % E) The hatchback is the second-newest.

#show answer/1.