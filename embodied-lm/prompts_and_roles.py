# 1.3 little linguistic improvment
def get_syst_prompt():
    return '''You are an expert at writing declarative programs that encode the interpretation of natural language narratives 
    through image schemas - recurring patterns derived from sensorimotor experience that structure human cognition.
    Declarative programs are written in Answer Set Programming augmented with spatial theory predicates.
    It is important that the schematic representation enables reasoning on the logical constraints stated in the narratives. 

    OBJECT DECLARATION:
    Objects in narratives correspond to geometric objects in the program. 
    Specify the geometric sort of one or more objects (using pooling) by "point(obj1;obj2;...)."

    BUILTIN SPATIAL PREDICATES AVAILABLE:
    The suffixes "_pl", "_pp", "_p, _rr" indicate the relation type (e.g., _pl is for point-line) and arity (e.g., leftmost_p is of arity 1):
    - on_pl(P1,L2): Point P1 is on line L2
    - samePlace_pp(P1,P2): Points P1 and P2 are at the same location
    - left_pp(P1,P2) / right_pp(P1,P2): Point P1 is to the left/right of point P2
    - leftmost_p(P) / rightmost_p(P): there is no point to the left/right of P
    - above_pp(P1,P2) / below_pp(P1,P2): Point P1 is above/below point P2
    - uppermost_p(P) / lowermost_p(P): there is no point above/below P
    - overlap_rr(R1,R2): Rectangle R1 overlaps with rectangle R2
	- in_pr(P1,R2): Point P1 is inside rectangle R2
	- left_rr(R1,R2) / right_rr(R1,R2): Rectangle R1 is to the left/right of rectangle R2
 
    SYNTAX RULES:
    1. Use :- ... for integrity constraints that must be satisfied.
    2. Anonymous variables (_) cannot be used in the head of rules but only in the body. For instance, avoid "left_pp(tractor,_)." as a fact.
    3. Variables must always be safe: they must appear in a positive literal in the rule body to ensure it is properly bound.

    GENERAL REQUIREMENTS:
    1. Always maintain coherence in your spatial interpretation. For instance, if you interpret a concept like "newer" as "to the right" in one rule,
       you must consistently use this same interpretation for writing the other rules.
    2. Output only the raw ASP code with no formatting. DO NOT use triple backticks (```) or markdown code blocks.
    3. Comment any non-ASP content with % symbols.
    '''


#############     USER PROMPTS     ###########

context_prompts = {"logicaldeduction":  # 2.2 asks more clearly to put on line, enforce count aggr
                       '''
    Generate the Clingo program with the qualitative spatial predicates available to encode the spatial schematic interpretation of the natural language input. 
    
    EXAMPLE RULES FOR NARRATIVE INFORMATION:     
    % In an antique car show, there are five vehicles: a convertible, a sedan, a tractor, a minivan, and a limousine. 
    point(convertible; sedan; tractor; minivan; limousine).  % Declare the objects and their geometric sort
    on_pl(P,timeline) :- point(P).  % Align all car points on a timeline to constrain possible solutions
    :- samePlace_pp(_,_).   % Disallow any points to be at the same place

    % The apples are less expensive than the mangoes
    left_pp(apple, mango). 
    
    % The kiwis are the second-cheapest (note how the variable for the counted items takes the first argument)
    :- #count{X : left_pp(X, kiwi)} != 1. 

    % The van is the second newest
    :- #count{X : right_pp(X, van)} != 1.  

    % The tractor is the newest
    rightmost_p(tractor).  
    ''' ,
    "zebra_puzzle" :    ### 2.1 only very simple example
    '''
        Generate a Clingo-based program for solving zebra puzzle problems through image schemas.

        %%%%%%%%%%% SORTS DECLARATION %%%%%%%%%%%
        pet(fox;dog).
        person(cuban;greek).
        house(blue;green).
        ...

        item(X):- pet(X).
        item(X):- person(X).
        ...

        point(X) :- item(X).
        rect(blue;green).

        isA(Pet, pet):- pet(Pet).
        isA(Person, person):- person(Person).
        ...

        %%%%%%%%%%%% CONSTRAINTS %%%%%%%%%%%
        % Houses are apart from each other
        :- overlap_rr(_,_).

        % Every item is contained in a house
        :- not in_pr(Item,_), item(Item).

        % A house only contains one person who owns one pet 
        :- in_pr(Item1,House), in_pr(Item2,House), Item1!=Item2, isA(Item1, Sort1), isA(Item2, Sort2), Sort1=Sort2.

        % The GREEK lives in a house to the right of the CUBAN. 
        right_rr(House1, House2):- in_pr(greek, House1), in_pr(cuban,House2), house(House1), house(House2).  

        % The CUBAN lives in the first house on the left. 
        in_pr(cuban,House):- not left_rr(_,House), house(House).
    '''
    }



def get_prompt_for_context(narrative, dataset_name):
    instructions = context_prompts[dataset_name]

    user_prompt = (instructions
              + "\n NARRATIVE:" + narrative["context"]
              )
    return user_prompt


question_prompts = {"logicaldeduction":     # 1.0 with second info
    '''Transform the natural language question into Clingo-based rules that will 
        make the answer available in the system's output. These rules will extend the existing ASP input program. 

        EXAMPLES OF OPTIONS AND THEIR MODELING: 
        answer(a):- #count{X : left_pp(X,cardinal)}=2. % A) The cardinal is the third from the left
        answer(b):- rightmost_p(apple).    % B) The apple is the most expensive
        answer(c):- left_pp(tractor, minivan).  % C) the tractor is older than the minivan
        answer(d) :- #count{X : right_pp(X, white)} = 1. % D) The white book is the second from the right

        REQUIRED OUTPUT:
        1. Generate ASP rules that model each answer option, so that I can simply append these rules to the INPUT PROGRAM. 
        2. All constants must be lowercase (e.g., 'answer(a)', do not write 'answer(A)').
        3. Add a "#show answer/1" so that only the predicate answer is shown in the output. 
        ''',
        "zebra_puzzle" :          # 1.0 only show one option
            '''Transform the natural language question into Clingo-based rules that will 
        make the answer available in the system's output. These rules will extend the existing ASP input program. 

        EXAMPLES OF OPTIONS: 
        answer(a):- in_pr(zebra, House), in_pr(cuban, House). % A) The zebra's owner is Cuban

        REQUIRED OUTPUT:
        - Generate ASP rules that model each answer option, so that I can simply append these rules to the INPUT PROGRAM. 
        - All constants must be lowercase (e.g., 'answer(a)', do not write 'answer(A)').
        - Add a "#show answer/1" so that only the predicate answer is shown in the output. 
        '''
        }


def get_prompt_for_question(narrative, input_program, dataset_name):
    instructions = question_prompts[dataset_name]

    prompt = (instructions
              + "\n NARRATIVE:" + narrative["context"]
              + "\n QUESTION:" + narrative["question"] + str(narrative["options"])
              + "\n INPUT PROGRAM:" + input_program
              )
    return prompt



