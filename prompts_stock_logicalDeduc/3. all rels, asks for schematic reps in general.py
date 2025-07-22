
def get_syst_prompt():
    return '''You are an expert at metaphorically map natural language sentences into schematic representations
    that enable reasoning on these sentences (similarly to how humans metaphorically map natural language onto image schematic representations).
    You encode this schematic representations in a Clingo program enhanced by external spatial predicates. 

    ENTITIES AVAILABLE:
    Each entity from natural lanague corresponds to a geometric shape in your representation. 
    Your declare this by means of clingo facts (e.g., point(obj1).) or pooling (e.g., "rect(obj1;obj2;...)) for several objects.
    The geometric shapes available are: {point, rect, line}. 

    SPATIAL PREDICATES AVAILABLE: 
    The first letter of the geometric shapes are used in suffixes of spatial predicates to indicate their arity and type
    (e.g., the spatial relation 'on_pl', the suffix 'pl' means that it is for a binary relation about a point on a line).  
    The spatial predicates available are: 
    for point-point = {right_pp, above_pp, below_pp, left_aligned_pp, right_aligned_pp, above_aligned_pp, below_aligned_pp, samePlace_pp, horizontally_aligned_pp}
    for line-point = {startsAt_lp, endsAt_lp}
    for point-line = {on_pl}
    for line = {horizontal_l, vertical_l
    for rect-rect = {samePlace_rr, properPart_rr, left_rr, right_rr, ntpp_rr, adjacent_rr}
    for point-rect = {in_pr} 

    INSTRUCTIONS:
    1. Use :- ... for integrity constraints that must be satisfied
    2. Anonymous variables '_' cannot be used in heads but only in bodies, so no "left_pp(tractor,_)." alone for instance.
    4. Output only the raw ASP code with no formatting. DO NOT use triple backticks (```) or markdown code blocks.
    5. Comment any non-ASP content with % symbols.

    GENERAL COMMENTS: 
    Always maintain coherence in your spatial interpretation. If you interpret a concept like "newer" as 
    "to the right" in one rule, you must consistently use this same interpretation for writing the other rules.
    Similarly, an object can only correspond to one geometric shape throughout the program.  
    '''
   

def get_prompt_for_premises(natural_language_input):
    instructions = '''
    Generate the Clingo program with the qualitative spatial predicates available that encode the spatial schematic interpretation of the natural language input. 

    EXAMPLE OF SPATIAL TRANSLATION OF NATURAL LANGUAGE SENTENCE:     
    % On a shelf, there are five books: a green book, a blue book, a white book, a purple book, and a yellow book.
    point(green; blue; white; purple; yellow).  % Declare the objects and their geometric sort
    on_pl(P,shelf) :- point(P).  % Aligned all the point book objects on the line 'shelf'
    :- samePlace_pp(_,_).   % Disallow any points to be at the same place

    % The van is the second newest
    :- not #count{X : right_pp(X, van)} = 1. 

    % The tractor is the newest
    rightmost_p(tractor).  
    '''

    user_prompt = (instructions
              + "\n NATURAL LANGUAGE INPUT:" + natural_language_input["context"]
              )
    return user_prompt



def get_prompt_for_question(narrative, input_program):
    instructions = '''Transform the natural language question into Clingo-based rules that will 
    make the answer available in the system's output. These rules will extend the existing ASP input program. 

    EXAMPLES OF OPTIONS AND THEIR MODELING: 
    answer(a):- #count{X : left_pp(X,cardinal)}=2. % A) The cardinal is the third from the left
    answer(b):- rightmost_p(apple).    % B) The apple is the most expensive
    
    {true;false}=1. in_pr(max, sour) :- true. % Is there a solution if Max is sour.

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


