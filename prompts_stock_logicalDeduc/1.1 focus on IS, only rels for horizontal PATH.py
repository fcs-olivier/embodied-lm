
def get_syst_prompt():
    return '''You are an expert at writing declarative programs that encode the interpretation of natural language narratives 
    through the lens of image schemas - recurring patterns derived from sensorimotor experience that structure human cognition.
    Declarative programs are written in Answer Set Programming augmented with spatial theory predicates.

    BUILTIN SPATIAL PREDICATES AVAILABLE:
    - on_pl(P1,L2): Point P1 is on line L2.
    - left_pp(P1,P2): Point P1 is to the left of point P2.
    - right_pp(P1,P2): Point P1 is to the right of point P2.
    - samePlace_pp(P1,P2): Points P1 and P2 are at the same location.
    - leftmost_p(P): there is no point to the left of P.
    - rightmost_p(P): there is no point to the right of P.

    SYNTAX RULES:
    1. Object Declaration: specify the geometric sort of one or several (using pooling) objects by "point(obj1;obj2;...)."
    2. Constraints: Use :- ... for integrity constraints that must be satisfied
    3. Anonymous variables (_) cannot be used in heads but only in bodies, so no "left_pp(tractor,_)." alone for instance.
    4. The suffix "_pl", "_pp", "_p" indicates the relation type (e.g., _pl is for point-line) and arity (e.g., leftmost_p is of arity 1).

    GENERAL REQUIREMENTS:
    1. Always maintain coherence in your spatial interpretation. For instance, if you interpret a concept like "newer" as "to the right" in one rule,
       you must consistently use this same interpretation for writing the other rules.
    2. Output only the raw ASP code with no formatting. DO NOT use triple backticks (```) or markdown code blocks.
    3. Comment any non-ASP content with % symbols.
    '''
   

def get_prompt_for_premises(narrative):
    instructions = '''
    Generate the Clingo-based program with qualitative spatial predicates that leverages the source-path-goal image schema defined as a line for interpreting a narrative.

    EXAMPLE RULES FOR NARRATIVE INFORMATION:     
    % On a shelf, there are five books: a green book, a blue book, a white book, a purple book, and a yellow book.
    point(green; blue; white; purple; yellow).  % Declare the objects and their geometric sort
    on_pl(P,shelf) :- point(P).  % Aligned all the point book objects on the line 'shelf'
    :- samePlace_pp(_,_).   % Disallow any points to be at the same place

    % The apples are less expensive than the mangoes
    left_pp(apple, mango). 
    
    % The kiwis are the second-cheapest
    :- not #count{X : left_pp(X, kiwi)} = 1. 

    % The van is the second newest
    :- not #count{X : right_pp(X, van)} = 1.  

    % The tractor is the newest
    rightmost_p(tractor).  
    '''

    user_prompt = (instructions
              + "\n NARRATIVE:" + narrative["context"]
              )
    return user_prompt



def get_prompt_for_question(narrative, input_program):
    instructions = '''Transform the natural language question into Clingo-based rules that will 
    make the answer available in the system's output. These rules will extend the existing ASP input program. 

    EXAMPLES OF OPTIONS AND THEIR MODELING: 
    answer(a):- #count{X : left_pp(X,cardinal)}=2. % A) The cardinal is the third from the left
    answer(b):- rightmost_p(apple).    % B) The apple is the most expensive
    answer(c):- left_pp(tractor, minivan).  % C) the tractor is older than the minivan
    answer(d) :- #count{X : right_pp(X, white)} = 1. % D) The white book is the second from the right

    REQUIRED OUTPUT:
    - Generate ASP rules that model each answer option, so that I can simply append these rules to the INPUT PROGRAM. 
    - All constants must be lowercase (e.g., 'answer(a)', do not write 'answer(A)').
    - Add a "#show answer/1" so that only the predicate answer is shown in the output. 
    '''

    prompt = (instructions
              + "\n NARRATIVE:" + narrative["context"]
              + "\n QUESTION:" + narrative["question"] + str(narrative["options"])
              + "\n INPUT PROGRAM:" + input_program
              )
    return prompt


