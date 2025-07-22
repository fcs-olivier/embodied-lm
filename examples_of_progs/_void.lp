%%%%%%%%%%%%%%%%%%%%%   24  %%%%%%%%%%%%%%%%%%%%%%%
% Declare the points for each vehicle
point(truck; station_wagon; motorcycle; limousine; hatchback).

% Align all points on the imaginary "car_show" line
on_pl(P, car_show) :- point(P).

% Constraints that arise from the narrative

% The motorcycle is the second-newest
:- not #count{X : left_pp(X, motorcycle)} = 3.

% The truck is newer than the limousine
left_pp(truck, limousine).

% The motorcycle is older than the station wagon
right_pp(motorcycle, station_wagon).

% The limousine is newer than the hatchback
left_pp(limousine, hatchback).

% Disallow any two points to be at the same place
:- samePlace_pp(_, _).
 
%%%%%%%%%%%%%%%%%%%%   28     %%%%%%%%%%%%%%%%%%

% Declare the points for each vehicle
point(convertible; bus; minivan; truck; sedan).

% Align all points on the imaginary "car_show" line
on_pl(P, car_show) :- point(P).

% Constraints that arise from the narrative

% The convertible is newer than the truck
left_pp(convertible, truck).

% The minivan is the newest
rightmost_p(minivan).

% The bus is the third-newest
:- not #count{X : left_pp(X, bus)} = 2.

% The truck is newer than the sedan
left_pp(truck, sedan).

% Disallow any two points to be at the same place
:- samePlace_pp(_, _).

%%%%%%%%%%%%%%%%%%%%   29     %%%%%%%%%%%%%%%%%%

 % Declare the points for each vehicle
point(truck; station_wagon; motorcycle; convertible; hatchback).

% Align all points on the imaginary "car_show" line
on_pl(P, car_show) :- point(P).

% Constraints that arise from the narrative

% The convertible is newer than the truck
left_pp(convertible, truck).

% The station wagon is newer than the hatchback
left_pp(station_wagon, hatchback).

% The convertible is older than the hatchback
right_pp(convertible, hatchback).

% The station wagon is the second-newest
:- not #count{X : left_pp(X, station_wagon)} = 3.

% Disallow any two points to be at the same place
:- samePlace_pp(_, _).
 
%%%%%%%%%%%%%%%%%%%%   38     %%%%%%%%%%%%%%%%%%

% Declare the points for each vehicle
point(sedan; convertible; station_wagon; bus; motorcycle).

% Align all points on the imaginary "car_show" line
on_pl(P, car_show) :- point(P).

% Constraints that arise from the narrative

% The sedan is the second-newest
:- not #count{X : left_pp(X, sedan)} = 3.

% The station wagon is newer than the convertible
left_pp(station_wagon, convertible).

% The sedan is older than the motorcycle
right_pp(sedan, motorcycle).

% The bus is the oldest
leftmost_p(bus).

% Disallow any two points to be at the same place
:- samePlace_pp(_, _).



%%%%%%%%%%%%%%%%%%%%%  42   %%%%%%%%%%%%%%%%%%%ù

% Declare the points for each vehicle
point(minivan; limousine; sedan; tractor; hatchback).

% Align all points on the imaginary "car_show" line
on_pl(P, car_show) :- point(P).

% Constraints that arise from the narrative

% The tractor is the second-newest
:- not #count{X : left_pp(X, tractor)} = 3.

% The limousine is newer than the hatchback
left_pp(limousine, hatchback).

% The limousine is older than the sedan
right_pp(limousine, sedan).

% The minivan is newer than the sedan
left_pp(minivan, sedan).

% Disallow any two points to be at the same place
:- samePlace_pp(_, _).
 
 

