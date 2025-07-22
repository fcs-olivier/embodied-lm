point(minivan; limousine; sedan; tractor; hatchback).

% All vehicles are aligned on a line representing their order in terms of age
on_pl(P,vehicle_line) :- point(P).

% Ensure no two vehicles are in the same position
:- samePlace_pp(_, _).

% The tractor is the second-newest
:- not #count{X : right_pp(X, tractor)} = 1.

% The limousine is newer than the hatchback
right_pp(limousine, hatchback).

% The limousine is older than the sedan
left_pp(limousine, sedan).

% The minivan is newer than the sedan
right_pp(minivan, sedan).
 
answer(a) :- leftmost_p(minivan).
answer(b) :- leftmost_p(limousine).
answer(c) :- leftmost_p(sedan).
answer(d) :- leftmost_p(tractor).
answer(e) :- leftmost_p(hatchback).

#show answer/1.