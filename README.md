# Self-Optimizing Agent Pipeline (Feedback Based Prompt Tuner)

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
This project demonstrates an agentic self-optimization loop for Prompt Engineering. A "Generator" LLM attempts a task using a baseline prompt. An "Evaluator" LLM grades the output. If the grade is below the target threshold, the Evaluator modifies the Generator's prompt to be more precise, and the loop repeats until the standard is met (or max iterations are reached).

## Features
- **Generator/Evaluator Loop:** Uses two distinct LLM personas to generate and critique.
- **Autonomous Prompt Rewriting:** The system dynamically adjusts its own instructions.
- **Fail-Safe Mechanism:** Incorporates a `MAX_ITERATIONS` limit to prevent infinite API cost loops.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
Run the script to observe the self-optimizing loop in action:
```bash
python src/prompt_tuner.py --goal "Write a precise, two-sentence explanation of Quantum Computing for a 5-year-old."
```
