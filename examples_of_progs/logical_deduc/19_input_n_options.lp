point(tractor; station_wagon; bus; motorcycle; minivan).  % Declare the objects and their geometric sort
on_pl(V, car_show_line) :- point(V).  % Align all vehicle objects on the line 'car_show_line'

% Enforce unique positions for all vehicles
:- samePlace_pp(_, _).

% The minivan is older than the motorcycle (older = to the left)
left_pp(minivan, motorcycle).

% The bus is the newest (newest = rightmost)
rightmost_p(bus).

% The tractor is the third-newest
:- not #count{X : right_pp(X, tractor)} = 2.

% The station wagon is the second-oldest
:- not #count{X : left_pp(X, station_wagon)} = 1.
 
answer(a):- rightmost_p(tractor).  % A) The tractor is the newest.
answer(b):- rightmost_p(station_wagon).  % B) The station wagon is the newest.
answer(c):- rightmost_p(bus).  % C) The bus is the newest.
answer(d):- rightmost_p(motorcycle).  % D) The motorcycle is the newest.
answer(e):- rightmost_p(minivan).  % E) The minivan is the newest.

#show answer/1.