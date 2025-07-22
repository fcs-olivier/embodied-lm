% Declare the objects and their geometric sort
point(truck; station_wagon; motorcycle; limousine; hatchback).

% Align all the point vehicle objects on the line 'show_line'
on_pl(V, show_line) :- point(V).

% Disallow any points to be at the same place
:- samePlace_pp(_, _).

% The motorcycle is the second-newest
:- not #count{X : right_pp(X, motorcycle)} = 1.

% The truck is newer than the limousine
right_pp(truck, limousine).

% The motorcycle is older than the station wagon
left_pp(motorcycle, station_wagon).

% The limousine is newer than the hatchback
right_pp(limousine, hatchback).
 
% A) The truck is the newest.
answer(a) :- rightmost_p(truck).

% B) The station wagon is the newest.
answer(b) :- rightmost_p(station_wagon).

% C) The motorcycle is the newest.
answer(c) :- rightmost_p(motorcycle).

% D) The limousine is the newest.
answer(d) :- rightmost_p(limousine).

% E) The hatchback is the newest.
answer(e) :- rightmost_p(hatchback).

#show answer/1.