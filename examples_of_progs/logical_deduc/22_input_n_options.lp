point(green; blue; brown; gray; red).
on_pl(P, shelf) :- point(P).
:- samePlace_pp(_, _).

left_pp(green, brown).
left_pp(gray, blue).
right_pp(green, blue).
leftmost_p(red).
 
answer(a) :- #count{X : left_pp(brown, X)} = 1.
answer(b) :- #count{X : left_pp(blue, X)} = 1.
answer(c) :- #count{X : left_pp(green, X)} = 1.
answer(d) :- #count{X : left_pp(gray, X)} = 1.
answer(e) :- #count{X : left_pp(red, X)} = 1.

#show answer/1.

"A) The green book is the second from the right.",
            "B) The blue book is the second from the right.",
            "C) The brown book is the second from the right.",
            "D) The gray book is the second from the right.",
            "E) The red book is the second from the right."