# Day 3 – Build an AI Agent with LangChain

## Overview
Day 3 focuses on understanding AI agents and building a simple bakery assistant using Python and LangChain.

## Tools and Technologies
- Python
- Google Colab
- LangChain
- Groq API
- CSV

## Experiments

### Experiment 1 – Your Business
Created a system prompt for Sweet Crumbs Home Bakery with its role, facts, rules and response format.

### Experiment 2 – Your Tests
Created a `tests.csv` file containing customer questions and expected keywords. Ran the tests and calculated the pass rate.

### Experiment 3 – Improve
Improved the system prompt by making the instructions clearer and ran the tests again to compare the results.

### Experiment 4 – Switch Temperature
Changed the model temperature to 1.0 and ran the tests twice to observe changes in the responses and pass rates.

### Experiment 5 – Agent or Not?
Classified three bakery tasks into:
- Plain code
- One LLM call
- Agent

## Files
- `Day3.ipynb` – Python code for all experiments.
- `tests.csv` – Customer questions and expected keywords.
- `README.md` – Project description and experiment details.

## How to Run
1. Open Google Colab.
2. Create a new notebook.
3. Add your Groq API key as a Colab Secret named `GROQ_API_KEY`.
4. Run the setup cells first.
5. Execute each experiment in order.
6. Observe and record the outputs.

## Learning Outcomes
- Understood the difference between a chatbot and an AI agent.
- Learned the basics of LangChain.
- Created and tested a system prompt.
- Used CSV files for testing responses.
- Understood the effect of temperature on AI responses.
- Learned when to use plain code, an LLM call or an agent.

## Conclusion
Successfully completed the Day 3 activities by creating a bakery assistant, testing its responses, improving its prompt and understanding the basic concepts of AI agents.
