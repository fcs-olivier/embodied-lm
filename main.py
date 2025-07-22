
from config import args
from prompts_and_roles import *
from GPT import GPTFactory
from config import args
from clingo import clingo_main
from clingdia.clingdia_main import ClingdiaApp
import datetime
import os
import json
#from test_DB import test_DB


#dataset_name = "prontoqa"
#dataset_name = "folio"
#dataset_name = "ar-lsat"
#dataset_name = "logicaldeduction"
dataset_name = "_mySentence"



if __name__ == '__main__':
    # Clear the txt file from the previous run and used to collect the output
    with open(f"gen_progs/sol_probs_{dataset_name}.lp", 'w') as file:
        file.write("%EMBODIED-LM output, run at: {}\n".format(datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    with open(f'datasets/{dataset_name}.json', 'r') as file:
        problems = json.load(file)
    # switch between the 2 lines below to select the model
    gpt_interface = GPTFactory("gpt-4o", args.api_key)
    #gpt_interface = GPTFactory("gpt-3.5-turbo", args.api_key)
    #gpt_interface = GPTFactory(None, args.api_key)
    for idx, problem in enumerate(problems):
        ### (1) generate the program
        syst_prompt = get_syst_prompt()
        gpt_interface.add_syst_prompt(syst_prompt)
        prompt_for_premises = get_prompt_for_premises(problem)
        gpt_interface.add_user_prompt(prompt_for_premises)
        attempt = 1
        correct_prog = False
        while attempt < 4 and not correct_prog:
            ### (2) correct the program if syntactic errors or unsatisfiable
            print(" ##### Generation input prog of problem, attempt :", attempt)
            input_program = gpt_interface.predict()
            clingdia_input_file = f"gen_progs/{idx}_input.lp"
            with open(clingdia_input_file, 'w') as file:
                file.write(input_program)
            print("##### Program sent to Clingdia for SYNTAX CHECKING")
            clingdia_args = [clingdia_input_file, "1", "-V0", "-Wno-atom-undefined", "--project=show", "--enum-mode=cautious"]
            clingdia_exit_code = clingo_main(ClingdiaApp(), clingdia_args)
            if clingdia_exit_code == 65 or clingdia_exit_code == 20 :
                if clingdia_exit_code == 65 : 
                    issue_type = "the program has a syntactic ERROR"
                elif clingdia_exit_code == 20 : 
                    issue_type = "the program is unsatisfiable"
                print(f"{issue_type} in the program generated")
                os.rename(f"gen_progs/{idx}_input.lp", f"gen_progs/{idx}_input_attempt_{attempt}_with_{issue_type}.lp")
                gpt_interface.remove_incorrect_prog()
                attempt += 1
            else:
                print("A correct satisfiable program has been created")
                correct_prog = True
        if not correct_prog:
            print("Failed to generate a valid program after 3 attempts, I'll skip to the next problem")
            with open(f"gen_progs/sol_probs_{dataset_name}.lp", 'a') as file:
                file.write(f" ####### Problem {idx}:\n")
                file.write("Failed to generate a correct ASP program.\n\n\n")
            print(f"PROCESS {idx} ENDED WITHOUT SYMBOLIC PROGRAM")
            continue # go to the next problem
        
        ### pass two lines in the file before adding options for answer
        with open(f"gen_progs/{idx}_input.lp", 'a') as file: file.write("\n \n")
            
        ## (3) append rules for answer
        prompt_for_question = get_prompt_for_question(problem, input_program)
        gpt_interface.add_user_prompt(prompt_for_question)
        attempt = 1
        correct_prog = False
        while attempt < 4 and not correct_prog:
            print(" ##### Generation of rules for options, attempt :", attempt)
            rules_for_answers = gpt_interface.predict()
            with open(f"gen_progs/{idx}_input.lp", 'r') as file:
                input_without_options = file.read()
            with open(f"gen_progs/{idx}_input_n_options.lp", 'w') as file:
                file.write(input_without_options)
            with open(f"gen_progs/{idx}_input_n_options.lp", 'a') as file:
                file.write(rules_for_answers)

            print("##### Program sent to Clingdia for FINDING ANSWERS")
            clingdia_input_file_with_opts = f"gen_progs/{idx}_input_n_options.lp"  # Fixed: use the correct input file with options
            clingdia_args = [clingdia_input_file_with_opts, "8", "-V0", "-Wno-atom-undefined", "--project=show", "--enum-mode=cautious", "--quiet=1"]
            clingdiaApp = ClingdiaApp()
            clingdia_exit_code = clingo_main(clingdiaApp, clingdia_args)
            print("##### End of Clingdia processing")
            if clingdia_exit_code == 65 or clingdia_exit_code == 20 :
                if clingdia_exit_code == 65 : 
                    issue_type = "the program with options has a syntactic ERROR"
                elif clingdia_exit_code == 20 : 
                    issue_type = "the program with options is unsatisfiable"
                print(f"{issue_type} in the program with options generated")
                os.rename(f"gen_progs/{idx}_input.lp", f"gen_progs/{idx}_input_wiht_options_attempt_{attempt}_with_{issue_type}.lp")
                gpt_interface.remove_incorrect_prog()
                attempt += 1
            else:
                with open(f"gen_progs/sol_probs_{dataset_name}.lp", 'a') as file:
                    file.write(f" ####### Problem {idx}:\n")
                    file.write(f"CLINGDIA ANSWER:{clingdiaApp.answers}"+ "\n")
                    file.write("GOLD ANSWER:   " + problem["answer"] + "\n\n\n")
                print("The answer to the question has been added to the general solution file. ")
                correct_prog = True
        if not correct_prog:
            print("Failed to generate a valid program with options after 3 attempts")
            with open(f"gen_progs/sol_probs_{dataset_name}.lp", 'a') as file:
                file.write(f" ####### Problem {idx}:\n")
                file.write("Failed to generate valid program with options after 3 attempts.\n\n\n")
            print(f"PROCESS {idx} ENDED WITHOUT SYMBOLIC PROGRAM")
        gpt_interface.clear_conv()

        print(f"PROCESS {idx} ENDED SUCCESSFULLY")
    