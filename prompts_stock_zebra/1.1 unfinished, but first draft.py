
def get_syst_prompt():
    return '''You are an expert at writing declarative programs that encode the interpretation of natural language narratives 
    through the lens of image schemas - recurring patterns derived from sensorimotor experience that structure human cognition.
    Declarative programs are written in Answer Set Programming augmented with spatial theory predicates.

    BUILTIN SPATIAL PREDICATES AVAILABLE:
    - on_pl(P1,L2): Point P1 is on line L2
    - samePlace_pp(P1,P2): Points P1 and P2 are at the same location
    - left_pp(P1,P2) / right_pp(P1,P2): Point P1 is to the left/right of point P2
    - leftmost_p(P) / rightmost_p(P): there is no point to the right of P
    - above_pp(P1,P2) / below_pp(P1,P2): Point P1 is above/below point P2
    - uppermost_p(P) / lowermost_p(P): There is no point above/below P
    - overlap_rr(R1,R2): Rectangle R1 overlaps with rectangle R2
	- in_pr(P1,R2): Point P1 is inside rectangle R2
	- left_rr(R1,R2)/ right_rr(R1,R2): Rectangle R1 is to the left/right of rectangle R2
 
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
        Generate the Clingo program with the qualitative spatial predicates available that encode the spatial schematic interpretation of the natural language input. 

		
		EXAMPLE OF SPATIAL TRANSLATION OF NATURAL LANGUAGE SENTENCE: 
		    "context": "There are three houses painted in different colors: blue, red and green. 1. TEA is drunk in the RED house. 2. The CUBAN drinks MILK. 3. The SWISS lives in the first house on the left. 4. The GREEK lives in a house to the right of the CUBAN. 5. BEERS are drunk in a house to the right of the FOX’s owner. 6. The DOG’s owner lives to the left of the house where the GREEK lives. 7. The ZEBRA’s owner lives in the BLUE house.",

		% There are three houses painted blue, red and green
		house(blue; red; green).

        % TEA is drunk in the RED house.
		
		
		% Define supersorts as union of other object types
		item(X) :- beverage(X).
		
		% Commonsense constraints
		:- overlap_rr(_,_).  % Houses don't overlap
		
		% Type classification rules
		isA(X, beverage) :- beverage(X).
		
		% Containment constraints
		:- not in_pr(Item,_), item(Item).  % Every item must be in some house
		:- in_pr(Item1,House), in_pr(Item2,House), Item1!=Item2, isA(Item1,Sort), isA(Item2,Sort).  % One item per type per house
		
		% Spatial relationship patterns:
		% - Direct containment: in_pr(item, house)
		% - Leftmost position: in_pr(item, House) :- not left_rr(_, House), house(House)
		% - Relative positioning: left_rr(House1, House2) :- in_pr(item1, House1), in_pr(item2, House2)
		
		Transform the following problem into a Clingo program using these patterns:
    '''

    user_prompt = (instructions
              + "\n NARRATIVE:" + narrative["context"]
              )
    return user_prompt



def get_prompt_for_question(narrative, input_program):
    instructions = '''Transform the natural language question into Clingo-based rules that will 
    make the answer available in the system's output. These rules will extend the existing ASP input program. 

    EXAMPLES OF OPTIONS AND THEIR MODELING: 
    answer(a):- in_pr(zebra, House), in_pr(cuban, House). % A) The zebra's owner is Cuban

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


