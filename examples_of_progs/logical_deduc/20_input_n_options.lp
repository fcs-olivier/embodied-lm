point(blue_jay; raven; crow; falcon; quail).  % Declare the birds as points
on_pl(B, branch) :- point(B).  % Place all birds on the line 'branch'
:- samePlace_pp(_, _).  % Avoid any birds being at the same place

left_pp(crow, quail).  % The crow is to the left of the quail
leftmost_p(falcon).  % The falcon is the leftmost
right_pp(blue_jay, quail).  % The blue jay is to the right of the quail

% The raven is the second from the left
:- not #count{X : left_pp(X, raven)} = 1.
 
answer(a):- #count{X : left_pp(X, blue_jay)} = 1.  % A) The blue jay is the second from the left.
answer(b):- #count{X : left_pp(X, raven)} = 1.  % B) The raven is the second from the left.
answer(c):- #count{X : left_pp(X, crow)} = 1.  % C) The crow is the second from the left.
answer(d):- #count{X : left_pp(X, falcon)} = 1.  % D) The falcon is the second from the left.
answer(e):- #count{X : left_pp(X, quail)} = 1.  % E) The quail is the second from the left.

#show answer/1.