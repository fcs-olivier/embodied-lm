% Declare the geometric sort for the bird objects
point(owl; cardinal; robin; hummingbird; crow).

% Aligned all the point bird objects on the line 'branch'
on_pl(P, branch) :- point(P).

% Disallow any points to be at the same place
:- samePlace_pp(_, _).

% The hummingbird is to the left of the owl
left_pp(hummingbird, owl).

% The hummingbird is to the right of the cardinal
right_pp(hummingbird, cardinal).

% The crow is to the left of the robin
left_pp(crow, robin).

% The owl is to the left of the crow
left_pp(owl, crow).
 
% Option A) The owl is the leftmost
answer(a) :- leftmost_p(owl).

% Option B) The cardinal is the leftmost
answer(b) :- leftmost_p(cardinal).

% Option C) The robin is the leftmost
answer(c) :- leftmost_p(robin).

% Option D) The hummingbird is the leftmost
answer(d) :- leftmost_p(hummingbird).

% Option E) The crow is the leftmost
answer(e) :- leftmost_p(crow).

#show answer/1.