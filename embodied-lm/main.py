import argparse
import datetime
import os
import json
from config import args
from prompts_and_roles import *
from GPT import GPTFactory
from clingo import clingo_main
from clingdia.clingdia_main import ClingdiaApp


def parse_arguments():
    """Parse command line arguments for dataset selection only."""
    parser = argparse.ArgumentParser(description='EMBODIED-LM: Process logical reasoning datasets')
    
    # Dataset selection - only the 3 you have
    parser.add_argument('--dataset', '-d', 
                       choices=['logicaldeduction', 'zebra_puzzle'],
                       required=True,
                       help='Dataset to process')
    
    return parser.parse_args()


def create_output_folder(dataset_name):
    """Create a new output folder with timestamp and dataset name."""
    timestamp = datetime.datetime.now().strftime("%y%m%d-%Hh%M")
    folder_name = f"output_{timestamp}_{dataset_name}"
    os.makedirs(folder_name)
    return folder_name


def setup_output_file(output_folder, dataset_name):
    """Initialize the output file for collecting results."""
    with open(f"{output_folder}/solutions_{dataset_name}.lp", 'w') as file:
        file.write("%EMBODIED-LM output, run at: {}\n".format(
            datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")))


def load_scenarios(dataset_name):
    """Load scenarios from the dataset JSON file."""
    with open(f'datasets/{dataset_name}.json', 'r') as file:
        return json.load(file)


def initialize_gpt_interface():
    """Initialize and return the GPT interface."""
    # Switch between models as needed
    return GPTFactory("gpt-4o", args.api_key)
    # return GPTFactory("gpt-3.5-turbo", args.api_key)
    # return GPTFactory(None, args.api_key)


def validate_program_with_clingo(program_content, file_path, clingdia_args):
    """
    Validate a program using Clingo.
    Returns (exit_code, clingdiaApp_instance)
    """
    with open(file_path, 'w') as file:
        file.write(program_content)
    
    print("##### Program sent to Clingdia for validation")
    clingdiaApp = ClingdiaApp()
    exit_code = clingo_main(clingdiaApp, clingdia_args)
    
    return exit_code, clingdiaApp


def handle_program_error(exit_code, idx, file_path, attempt, prog_type, output_folder):
    """
    Handle program errors and rename files accordingly.
    Returns the issue type description or None if no error.
    """
    if exit_code == 65:
        issue_type = f"the {prog_type} has a syntactic ERROR"
    elif exit_code == 20:
        issue_type = f"the {prog_type} is unsatisfiable"
    else:
        return None
    
    print(f"{issue_type} in the {prog_type} generated")
    new_name = f"{output_folder}/scenario_{idx}_{prog_type}_attempt_{attempt}_with_{issue_type.replace(' ', '_')}.lp"
    os.rename(file_path, new_name)
    return issue_type


def generate_context_program(gpt_interface, scenario, idx, output_folder, dataset_name):
    """
    Generate and validate the context program.
    Returns the program content if successful, None otherwise.
    """
    # Setup GPT with system prompt
    gpt_interface.clear_conv()
    syst_prompt = get_syst_prompt()
    gpt_interface.add_syst_prompt(syst_prompt)
    prompt_for_context = get_prompt_for_context(scenario, dataset_name)
    gpt_interface.add_user_prompt(prompt_for_context)
    
    # Try up to 3 attempts
    for attempt in range(1, 4):
        print(f"##### Generation input prog of scenario, attempt: {attempt}")
        input_program = gpt_interface.predict()
        
        # Validate the program
        clingdia_input_file = f"{output_folder}/scenario_{idx}_input.lp"
        clingdia_args = [clingdia_input_file, "1", "-V0", "-Wno-atom-undefined"]
        exit_code, _ = validate_program_with_clingo(
            input_program, clingdia_input_file, clingdia_args)
        
        # Check for errors
        error = handle_program_error(exit_code, idx, clingdia_input_file, attempt, "program", output_folder)
        
        if error is None:
            print("A correct satisfiable program has been created")
            return input_program
        else:
            gpt_interface.remove_incorrect_prog()
    
    print("Failed to generate a valid program after 3 attempts")
    return None


def generate_answer_rules(gpt_interface, scenario, input_program, idx, output_folder, dataset_name):
    """
    Generate and validate answer rules.
    Returns the answers if successful, None otherwise.
    """
    # Add spacing to the input file
    with open(f"{output_folder}/scenario_{idx}_input.lp", 'a') as file:
        file.write("\n \n")
    
    # Setup prompt for question
    prompt_for_question = get_prompt_for_question(scenario, input_program, dataset_name)
    gpt_interface.add_user_prompt(prompt_for_question)
    
    # Try up to 3 attempts
    for attempt in range(1, 4):
        print(f"##### Generation of rules for options, attempt: {attempt}")
        rules_for_answers = gpt_interface.predict()
        
        # Read the input program and append rules
        with open(f"{output_folder}/scenario_{idx}_input.lp", 'r') as file:
            input_without_options = file.read()
        
        # Create combined program
        combined_program = input_without_options + rules_for_answers
        clingdia_input_file_with_opts = f"{output_folder}/scenario_{idx}_input_with_options.lp"
        
        # Validate the combined program
        clingdia_args = [clingdia_input_file_with_opts, "8", "-V0", "-Wno-atom-undefined", 
                        "--project=show", "--enum-mode=cautious", "--quiet=1"]
        exit_code, clingdiaApp = validate_program_with_clingo(
            combined_program, clingdia_input_file_with_opts, clingdia_args)
        
        print("##### End of Clingdia processing")
        
        # Check for errors
        error = handle_program_error(exit_code, idx, clingdia_input_file_with_opts, 
                                    attempt, "program_with_options", output_folder)
        
        if error is None:
            print("The answer to the question has been found")
            return clingdiaApp.answers
        else:
            gpt_interface.remove_incorrect_prog()
    
    print("Failed to generate valid program with options after 3 attempts")
    return None


def write_result(output_folder, dataset_name, idx, scenario, clingdia_answer=None, error_msg=None):
    """Write the result for a scenario to the output file."""
    with open(f"{output_folder}/solutions_{dataset_name}.lp", 'a') as file:
        file.write(f" ####### scenario {idx}:\n")
        if error_msg:
            file.write(f"{error_msg}\n\n\n")
        else:
            file.write(f"CLINGDIA ANSWER:{clingdia_answer}\n")
            file.write(f"GOLD ANSWER:   {scenario['answer']}\n\n\n")


def process_single_scenario(gpt_interface, scenario, idx, dataset_name, output_folder):
    """
    Process a single scenario through the entire pipeline.
    Returns True if successful, False otherwise.
    """
    print(f"\n===== Processing scenario {idx} =====")
    
    # Step 1: Generate context program
    input_program = generate_context_program(gpt_interface, scenario, idx, output_folder, dataset_name)
    if input_program is None:
        write_result(output_folder, dataset_name, idx, scenario, 
                    error_msg="Failed to generate a correct ASP program.")
        print(f"PROCESS {idx} ENDED WITHOUT SYMBOLIC PROGRAM")
        return False
    
    # Step 2: Generate answer rules
    answers = generate_answer_rules(gpt_interface, scenario, input_program, idx, output_folder, dataset_name)
    if answers is None:
        write_result(output_folder, dataset_name, idx, scenario,
                    error_msg="Failed to generate valid program with options after 3 attempts.")
        print(f"PROCESS {idx} ENDED WITHOUT SYMBOLIC PROGRAM")
        return False
    
    # Step 3: Write successful result
    write_result(output_folder, dataset_name, idx, scenario, clingdia_answer=answers)
    print(f"PROCESS {idx} ENDED SUCCESSFULLY")
    return True


def main():
    # be default, zebra_puzzle tested
    

    # Parse command line arguments
    cli_args = parse_arguments()
    dataset_name = cli_args.dataset

    
    print(f"Processing dataset: {dataset_name}")
    
    # Create output folder with timestamp
    output_folder = create_output_folder(dataset_name)  # write info in the first line
    print(f"Output folder created: {output_folder}")
    
    # Initialize
    setup_output_file(output_folder, dataset_name)
    scenarios = load_scenarios(dataset_name)
    gpt_interface = initialize_gpt_interface()

    # Process all scenarios
    for idx, scenario in enumerate(scenarios):
        process_single_scenario(gpt_interface, scenario, idx, dataset_name, output_folder)


if __name__ == '__main__':
    main()