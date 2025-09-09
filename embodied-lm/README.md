

# Embodied-LM

Embodied-LM is a neurosymbolic system that builds representations for understanding language and reasoning based on image schemas (similarly to how humans do). The article is available at https://openreview.net/forum?id=bbYk2pD7qY. It is a first implementation of the theoretical idea explained in the article "Grounding Agent Reasoning in Image Schemas: A Neurosymbolic Approach to Embodied Cognition" accessible at https://www.ifaamas.org/Proceedings/aamas2025/pdfs/p2875.pdf


## Installation

```bash
# Create conda environment with Clingo
conda create -n embodied-lm -c conda-forge clingo
conda activate embodied-lm

# Install dependencies
pip install z3-solver         
pip install matplotlib        
pip install openai            
```

## Usage

To set up your API key, replace "YOUR_API_KEY_HERE" in the GPT.py file.

Embodied-LM so far is only tested on two types of scenarios: 
- logicalDeduction dataset (2023 Srivastava & al. - Beyond the Imitation Game: Quantifying and extrapolating the capabilities of language models) 
- a zebra-puzzle (aka Einstein riddle)

To launch Embodied-LM, open a terminal at your Embodied-LM folder and run

```python
python embodied-lm.py -d dataset_name
```
where dataset_name is one of logicaldeduction or zebra_puzzle.

## What it does
- Takes natural language scenario (logical deduction, zebra puzzle)
- Uses GPT-4 to generate an ASP program (context + option answers) based on image schemas 
- Computes possible spatial solutions with Clingo extended with spatial theory atoms and Z3 for spatial constraint solving
- Creates a timestamped output folder with the answer to the question within the Embodied-LM folder

## To go further
Advanced Clingo configuration options (e.g., witness display, space topology configuration) are not yet available through the main interface but are implemented and can be accessed directly.

## Citation
```
Olivier, F. & Bouraoui, Z. (2025). Towards a Neurosymbolic Reasoning System 
Grounded in Schematic Representations. To appear in 19th Conference on Neurosymbolic Learning and Reasoning.
```

## License

MIT