# Feedback Based Prompt Tuner: Automatic Prompt Optimization Loop

A small Python experiment in automatic prompt optimization: one model call generates an answer, a second grades it out of ten, a third rewrites the system prompt from the critique, and the loop repeats for up to four rounds or until the score reaches nine.

Full write-up: https://muhammadrauf.com/automatic-prompt-optimization-feedback-loop-python/

## Scope, read first

This is a loop sketch, not a prompt optimization tool. It tunes against one goal, judged by the same hardcoded model that wrote the answer, with no test set, no history, and no rollback. Without the package or API key it runs four rounds on mock placeholder text and presents that placeholder as the final optimized prompt with a success exit. API errors are treated as reply content. Treat a score of nine from this loop as a suggestion, not a certificate.

## Features

- Generator, evaluator, and prompt rewriter roles in one script
- Score and critique format requested from the evaluator
- Hard cap of four iterations, target score nine of ten
- Command line goal argument, bundled quantum computing example in the docs

## Installation

```bash
git clone https://github.com/muhammadrauf786/Feedback-Based-Prompt-Tuner.git
cd Feedback-Based-Prompt-Tuner
pip install -r requirements.txt
python src/prompt_tuner.py --goal "Write a precise, two-sentence explanation of Quantum Computing for a 5-year-old."
```

Set OPENAI_API_KEY in your environment for a live run. Python 3.9 or newer.

## Testing

```bash
python -m unittest discover -s tests -v
```

One import test exists and passed in the 2026-12-27 check. Probes that day found the mock placeholder loop with success exit, empty goal accepted, score parser turning fractions, decimals, lowercase labels, and trailing words into zero while accepting 99 and minus 3, last score line winning, and error text treated as content. Live improvement quality was not verified because the package was unavailable in the check environment.

## Limitations

- One goal, one self grading judge, no test set, history, comparison, or rollback
- Mock placeholder and API error text flow through as content to a success banner
- Score parser strict format, no range clamp, failed parse looks like a genuine zero
- Empty goal accepted, critique includes the score line, nothing saved to a file
- Hardcoded model, target, and round cap, unpinned dependency, no timeout, retry, or temperature
- Goal and output pasted into judge prompts without delimiters

## Contributing

See CONTRIBUTING.md. Failure behaviour and score parsing changes need tests first.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related AI automation work: https://muhammadrauf.com/ai-solutions/
