% Declare the objects and their geometric sort
point(convertible; bus; minivan; truck; sedan).

% Align all the point vehicle objects on the line 'show'
on_pl(P, show) :- point(P).

% Disallow any points to be at the same place
:- samePlace_pp(_, _).

% The convertible is newer than the truck (interpreted as to the right)
right_pp(convertible, truck).

% The minivan is the newest
rightmost_p(minivan).

% The bus is the third-newest
:- not #count{X : right_pp(X, bus)} = 2.

% The truck is newer than the sedan (interpreted as to the right)
right_pp(truck, sedan).
 
% A) The convertible is the second-newest.
answer(a) :- #count{X : right_pp(X, convertible)} = 1.

% B) The bus is the second-newest.
answer(b) :- #count{X : right_pp(X, bus)} = 1.

% C) The minivan is the second-newest.
answer(c) :- #count{X : right_pp(X, minivan)} = 1.

% D) The truck is the second-newest.
answer(d) :- #count{X : right_pp(X, truck)} = 1.

% E) The sedan is the second-newest.
answer(e) :- #count{X : right_pp(X, sedan)} = 1.

#show answer/1.