

------------------- 17. default rule that SHOULDN'T be triggered -------------------
% !! DOES NOT WORK

point(a;b).


samePlace_pp(a,b) :- not -samePlace_pp(a,b).

left_pp(a,b).

------------------- 16. default rule that SHOULD be triggered -------------------
% !! DOES NOT WORK


point(a;b).


samePlace_pp(a,b) :- not -samePlace_pp(a,b).


-------------------  15. strong negation -----------

-left_pp(a,b).
samePlace_pp(a,b).

%%%%%%%%%%%%%%%% EXPECTED OUTPUT
Answer: 1 
samePlace_pp(a,b)  -left_pp(a,b) 
samePlace_pp(b,a)



------------------- 14. strong negation -----------

left_pp(a,b).
left_pp(a,c).
-left_pp(b,c).

%%%%%%%%%%%%%%%% EXPECTED OUTPUT
Answer: 1 (Time: 0.012s)
left_pp(a,b) left_pp(a,c)  -left_pp(b,c) 
Answer: 2 (Time: 0.013s)
left_pp(a,b) left_pp(a,c)  -left_pp(b,c) 
left_pp(c,b)




-------------------  13. weak constraints with 'not' -----------
% we would like b and c to be on the same spot.  

left_pp(a,b).
left_pp(a,c).
:~ not samePlace_pp(b,c). [1@1]

%%%%%%%%%%%%%%%% EXPECTED OUTPUT
% only 2 answers since we are looking for the optimum. 
Answer: 1 (Time: 0.019s)
left_pp(a,b) left_pp(a,c) point(c) point(a) point(b) left_pp(b,c)
Optimization: 1
Answer: 2 (Time: 0.022s)
left_pp(a,b) left_pp(a,c) point(c) point(a) point(b) samePlace_pp(b,c) samePlace_pp(c,b)
Optimization: 0




-------------------  12. weak constraints that can be satisfied -----------
% if we can, we avoid placing c and b on the same spot. 

left_pp(a,b).
left_pp(a,c).
:~ samePlace_pp(b,c). [1@1]

%%%%%%%%%%%%%%%% EXPECTED OUTPUT
Answer: 1 
left_pp(a,b) left_pp(a,c) left_pp(c,b)
Optimization: 0



-------------------  11. weak constraints that cannot be satisfied -----------

left_pp(a,b).
left_pp(b,c).
:~ left_pp(a,c). [1@1]

%%%%%%%%%%%%%%%% EXPECTED OUTPUT
Answer: 1 
left_pp(a,b) left_pp(b,c) left_pp(a,c)
Optimization: 1



-------------------  10. rules for testing optional answers  -----------

left_pp(a, b).
left_pp(b, c).
:- not #count{X : right_pp(X, c)} = 1.  % only one elem to the right of c, as we'll see, can only be 'e'
:- not #count{X : left_pp(X, d)} = 1.   % so 'd' must be same place as 'b' or between 'a' and 'b'
answer(a):- #count{X : left_pp(X, e)} = 1.   % can never be triggered because 'e' as to be the one to the right of 'c'. 

%%%%%%%%%%%%%%%% EXPECTED OUTPUT
Answer 1: 
abcde
 d           % b and d at the same place
Answer 2:
adbce



-------------------  9. compound preds  -----------
% 3 solutions from indeterminate, but the leftmost should reduce to two 


left_pp(a,b).
left_pp(a,c). 
rightmost_p(c).

Answer: 1 (Time: 0.015s)
rightmost_p(c) left_pp(a,b) left_pp(a,c) right_pp(b,a) right_pp(c,a) rightmost_p(b)
Answer: 2 (Time: 0.017s)
rightmost_p(c) left_pp(a,b) left_pp(a,c) left_pp(b,c) right_pp(c,b) right_pp(b,a) right_pp(c,a)




-------------------  8. with Variables, samePlace_pp(P1,P2)  -----------
% P1 P2 should not be considered as objects, but grounded by the relevant objects 

point(a;b;c).
{samePlace_pp(P1,P2)}=1:- point(P1), point(P2), P1!=P2.

%%%%%%%%%%%%%%%% EXPECTED OUTPUT
Answer: 1
point(a) point(b) point(c) 
samePlace_pp(a,b)
samePlace_pp(b,a) 
samePlace_pp(a,c) 
samePlace_pp(c,a)
samePlace_pp(b,c) 
samePlace_pp(c,b) 



------------------- 7.left(ab)left(cd) -------------------


left_aligned_pp(a,b).
left_aligned_pp(c,d).
:- samePlace_pp(_,_).


%%%%%%%%%%%%%%%% EXPECTED OUTPUT
Answers:
1:    AB cd
2:    AB cd (but with objects cd on a different y)
3: c  AB d
4: cd AB
5: A c B d
6: c A d B
7: A cd B



------------------- 6. #count -------------------
% first(a) should be true because we haven't indeed been able to find something that is to the left of a. 

left_pp(a,b).
first(a) :- #count{X : left_pp(X,a)}=0, point(P2).


%%%%%%%%%%%%%%%% EXPECTED OUTPUT
Answer: 1
left_pp(a,b) first(a) 





------------------- 5.indet+voidRule -------------------
% since we do not have 'a', the third rule should not be used. 
% This means we should exactly have the 3 same answers as in 3. with bc at the same position for the third one

left_pp(a,b).
left_pp(a,c).
left_pp(b,c):-a.


%%%%%%%%%%%%%%%% EXPECTED OUTPUT
Answer: 1
left_pp(a,b) left_pp(a,c) 
Answer: 2
left_pp(a,b) left_pp(a,c) left_pp(b,c)
Answer: 3
left_pp(a,b) left_pp(a,c) left_pp(c,b)

------------------- 4.indet+noSamePlace -------------------
% indet case where we normally have 3 answers but now the samePlace case with 'bc' is forbidden

left_aligned_pp(a,b).
left_aligned_pp(a,c).
:- samePlace_pp(_,_).


%%%%%%%%%%%%%%%% EXPECTED OUTPUT
Answer: 1 (Time: 0.016s)
left_aligned_pp(a,b) left_aligned_pp(a,c) left_aligned_pp(b,c)
Answer: 2 (Time: 0.017s)
left_aligned_pp(a,b) left_aligned_pp(a,c) left_aligned_pp(c,b)


------------------- 3.left(ab)left(ac) -------------------
% indet rel between b and c from the initial info. Third case where b and c are at the same place must also appear.


left_pp(a,b).
left_pp(a,c).


%%%%%%%%%%%%%%%% EXPECTED OUTPUT
Answer: 1
left_pp(a,b) left_pp(a,c)
Answer: 2
left_pp(a,b) left_pp(a,c) left_pp(b,c)
Answer: 3
left_pp(a,b) left_pp(a,c) left_pp(c,b)




------------------- 2.left(ab)left(bc) -------------------
% the relation left_pp(a,c) must be deduced and added to the stable (although not present in the input prog)


left_pp(a,b).
left_pp(b,c).


%%%%%%%%%%%%%%%% EXPECTED OUTPUT
Answer: 1
left_pp(a,b) left_pp(b,c) left_pp(a,c)



------------------- 1.left(ab) -------------------


left_pp(a,b).


%%%%%%%%%%%%%%%% EXPECTED OUTPUT
Answer: 1
left_pp(a,b) 



