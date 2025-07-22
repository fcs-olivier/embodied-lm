point(convertible; truck; bus; sedan; motorcycle). % Declare the objects and their geometric sort

on_pl(V,show) :- point(V). % Align all the point vehicle objects on the line 'show'

:- samePlace_pp(_, _). % Disallow any points to be at the same place

% The bus is newer than the truck
right_pp(bus, truck).

% The truck is newer than the convertible
right_pp(truck, convertible).

% The sedan is the second-oldest
:- not #count{X : left_pp(X, sedan)} = 1.

% The motorcycle is newer than the bus
right_pp(motorcycle, bus).
 
answer(a):- rightmost_p(convertible). % A) The convertible is the newest.
answer(b):- rightmost_p(truck).       % B) The truck is the newest.
answer(c):- rightmost_p(bus).         % C) The bus is the newest.
answer(d):- rightmost_p(sedan).       % D) The sedan is the newest.
answer(e):- rightmost_p(motorcycle).  % E) The motorcycle is the newest.

#show answer/1.