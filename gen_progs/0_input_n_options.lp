%%%%%%%%%%%%%%%%%%%%%%%%%%  SORTS  %%%%%%%%%%%%%%%%%%%%%%%%
point(tea; milk; beers; fox; dog; zebra; cuban; greek; swiss).
rect(blue; green; red).

beverage(tea; milk; beers).
pet(fox; dog; zebra).
person(cuban; greek; swiss).
house(blue; green; red).
item(X):- beverage(X).
item(X):- pet(X).
item(X):- person(X).

isA(Beverage, beverage) :- beverage(Beverage).
isA(Pet, pet) :- pet(Pet).
isA(Person, person) :- person(Person).

%%%%%%%%%%%%%%%%%%%%%%%%%%  Commonsense Knowledge  %%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Houses are apart from each other
:- overlap_rr(_, _).

% Every item is contained in a house
:- not in_pr(Item, _), item(Item).

% A house only contains one person who owns one pet and drinks one beverage
:- in_pr(Item1, House), in_pr(Item2, House), Item1 != Item2, isA(Item1, Sort1), isA(Item2, Sort2), Sort1 = Sort2.

% The SWISS lives in the first house on the left
in_pr(swiss, House) :- not left_rr(_, House), house(House).

% Ensure no two points are precisely at the same location
:- samePlace_pp(_, _).

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%  Clues  %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% 1. TEA is drunk in the RED house.
in_pr(tea, red).

% 2. The CUBAN drinks MILK.
in_pr(milk, House) :- in_pr(cuban, House).

% 3. The SWISS lives in the first house on the left. [Handled in commonsense knowledge]

% 4. The GREEK lives in a house to the right of the CUBAN.
right_rr(HouseG, HouseC) :- in_pr(greek, HouseG), in_pr(cuban, HouseC).

% 5. BEERS are drunk in a house to the right of the FOX’s owner.
right_rr(HouseB, HouseF) :- in_pr(beers, HouseB), in_pr(fox, HouseF).

% 6. The DOG’s owner lives to the left of the house where the GREEK lives.
left_rr(HouseD, HouseG) :- in_pr(dog, HouseD), in_pr(greek, HouseG).

% 7. The ZEBRA’s owner lives in the BLUE house.
in_pr(zebra, blue).
 
answer(a) :- in_pr(zebra, House), in_pr(cuban, House).
answer(b) :- in_pr(zebra, House), in_pr(swiss, House).
answer(c) :- in_pr(zebra, House), in_pr(greek, House).

#show answer/1.