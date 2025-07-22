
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
    3. Anonymous variables (_) cannot be used in the head of rules but only in the body, so no "left_pp(tractor,_)." alone for instance.
    4. The suffix "_pl", "_pp", "_p" indicates the relation type (e.g., _pl is for point-line) and arity (e.g., leftmost_p is of arity 1).

    GENERAL REQUIREMENTS:
    1. Always maintain coherence in your spatial interpretation. For instance, if you interpret a concept like "newer" as "to the right" in one rule,
       you must consistently use this same interpretation for writing the other rules.
    2. Output only the raw ASP code with no formatting. DO NOT use triple backticks (```) or markdown code blocks.
    3. Comment any non-ASP content with % symbols.
    '''
   





def get_prompt_for_premises(narrative):
    instructions = '''
        Generate a Clingo-based program for solving zebra puzzle problems using spatial predicates and constraints.

        EXAMPLE STRUCTURE FOR ZEBRA PUZZLE:

        %%%%%%%%%%%%%%%%%%%%%%%%%%  SORTS  %%%%%%%%%%%%%%%%%%%%%%%%
        point(tea;milk;beers;fox;dog;zebra;cuban;greek;swiss).
        rect(blue;green;red).

        beverage(tea;milk;beers).
        pet(fox;dog;zebra).
        person(cuban;greek;swiss).
        house(blue;green;red).
        item(X):- beverage(X).
        item(X):- pet(X).
        item(X):- person(X).

        isA(Beverage, beverage):- beverage(Beverage).
        isA(Pet, pet):- pet(Pet).
        isA(Person, person):- person(Person).

        %%%%%%%%%%%%%%%%%%%%%%%%%%  Commonsense Knowledge  %%%%%%%%%%%%%%%%%%%%%%%%%%%%%
        % Houses are apart from each other
        :- overlap_rr(_,_).

        rect(green).

        % Every item is contained in a house
        :- not in_pr(Item,_), item(Item).

        % A house only contains one person who owns one pet and drinks one beverage
        :- in_pr(Item1,House), in_pr(Item2,House), Item1!=Item2, isA(Item1, Sort1), isA(Item2, Sort2), Sort1=Sort2.

        % The CUBAN lives in the first house on the left. 
        in_pr(cuban,House):- not left_rr(_,House), house(House).

        :- samePlace_pp(_,_).


        %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%  Clues  %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
        % Translate each numbered clue from the narrative into Clingo constraints
        % Use spatial predicates like in_pr/2, left_rr/2, right_rr/2
        % Example patterns:
        % - "X is in Y house" -> in_pr(X, Y).
        % - "X drinks Y" -> in_pr(Y, House):- in_pr(X, House).
        % - "X lives to the left/right of Y" -> left_rr/right_rr predicates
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


