point(convertible; sedan; tractor; minivan; limousine).

on_pl(P, car_show) :- point(P).
:- samePlace_pp(_, _).

right_pp(tractor, minivan).  % The tractor is newer than the minivan
left_pp(tractor, limousine).  % The tractor is older than the limousine
left_pp(convertible, sedan).  % The convertible is older than the sedan

% The convertible is the second-newest
:- not #count{X : right_pp(X, convertible)} = 1.
 
answer(a) :- #count{X : right_pp(X, convertible)} = 1.
answer(b) :- #count{X : right_pp(X, sedan)} = 1.
answer(c) :- #count{X : right_pp(X, tractor)} = 1.
answer(d) :- #count{X : right_pp(X, minivan)} = 1.
answer(e) :- #count{X : right_pp(X, limousine)} = 1.

#show answer/1.