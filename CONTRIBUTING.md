# Contributing

Thanks for your interest in Feedback Based Prompt Tuner.

## Setup

- Python 3.9 or newer
- pip install -r requirements.txt
- python -m unittest discover -s tests -v

## Process

- Open an issue first for loop, scoring, or failure behaviour changes.
- Missing package, missing key, and API errors must fail clearly, never loop on placeholder text.
- Add tests for score formats, range clamping, empty goal, and error replies.
- Never commit real API keys. Use fake evaluator replies in tests.
