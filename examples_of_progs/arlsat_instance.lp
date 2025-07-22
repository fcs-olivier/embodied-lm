

% Four boys—Fred, Juan, Marc, and Paul—and three girls—Nita, Rachel, and Trisha—

boy(fred; juan; marc; paul). 
girl(nita; rachel; trisha). 
point(P):- boy(P).
point(P):- girl(P).
:- samePlace_pp(_,_).


% will be assigned to a row of five adjacent lockers, numbered consecutively 1 through 5, arranged along a straight wall. 

left_rr(1,2).
left_rr(2,3).
left_rr(3,4).
left_rr(4,5).

:- overlap_rr(_,_).

on_rl(Locker, ground) :- rect(Locker).


% The following conditions govern the assignment of lockers to the seven children: 
% Each locker must be assigned to either one or two children, and
:- not 0 < #count{Person : in_pr(Person, Locker)} < 3, rect(Locker).


% each child must be assigned to exactly one locker. 
:- not in_pr(Person, _), point(Person).

% Each shared locker must be assigned to one girl and one boy. 
:- in_pr(Person1, Locker), in_pr(Person2, Locker), Person1!= Person2, girl(Person1), not boy(Person2).
:- in_pr(Person1, Locker), in_pr(Person2, Locker), Person1!= Person2, boy(Person1), not girl(Person2).

% Juan must share a locker, but 
:- in_pr(juan, Locker), not #count{Person : in_pr(Person, Locker)} = 2.

% Rachel cannot share a locker. 
:- in_pr(rachel, Locker), in_pr(Person, Locker), Person!=rachel.

% Nita's locker cannot be adjacent to Trisha's locker. 
:- in_pr(nita, NitaLocker), in_pr(trisha, TrishaLocker), adjacent_rr(NitaLocker,TrishaLocker).

% Fred must be assigned to locker 3.
in_pr(fred, 3).

%#show in_pr/2.

% 0. 200006_1-G_1_1
% Which one of the following is a complete and accurate list of the children who must be among those assigned to shared lockers?
share(Person1):- in_pr(Person1, Locker), in_pr(Person2, Locker), Person1!= Person2.
#show share/1.


