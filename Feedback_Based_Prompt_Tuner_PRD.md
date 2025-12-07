# Product Requirements Document (PRD)

**Project Title:** Self-Optimizing Agent Pipeline (Feedback Based Prompt Tuner)
**Category:** Python - AI Agents & Orchestration
**Target Audience:** Prompt Engineers, AI Developers.

## 1. Executive Summary & Objective
The Self-Optimizing Agent Pipeline automatically iterates and improves its own system prompt based on a target goal. A "Generator" LLM runs a task using a base prompt. An "Evaluator" LLM grades the output. If the grade is below a threshold, the Evaluator rewrites the Generator's prompt to be more specific, and the loop repeats until the threshold is met.

## 2. Core Features & Capabilities
- **Iterative Loop:** A `while` loop that orchestrates LLM generation and evaluation.
- **Automated Prompt Tuning:** The system autonomously alters its own instructions to achieve better results.
- **Threshold Evaluation:** Uses a secondary LLM strictly as a grader returning a numerical score.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Key Libraries:** `openai`, `argparse`, `json`

### 3.1 Required Directory Structure
```text
Feedback_Based_Prompt_Tuner/
├── Feedback_Based_Prompt_Tuner_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   └── prompt_tuner.py
└── tests/
    └── test_prompt_tuner.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** Advanced Prompt Engineering.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Initial setup for Feedback Based Prompt Tuner`.
  - **Commit 2:** Message: `Add Generator and Evaluator LLM calls`.
  - **Commit 3:** Message: `Implement the self-optimization while loop`.

## 5. Security & Edge Cases
- **Infinite Loops:** An LLM might fail to ever reach the required score. The loop must have a hardcoded `MAX_ITERATIONS` (e.g., 5) to prevent infinite API usage and cost spikes.
