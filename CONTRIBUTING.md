# Contributing

Thanks for your interest in Local RAG Evaluator.

## Setup

- Python 3.9 or newer
- `pip install -r requirements.txt`
- Set OPENAI_API_KEY in your environment, never commit a real key

## Process

- Open an issue first for scoring, prompt, or output format changes.
- Add a fake judge test for any new path, no network calls in tests.
- A missing judge must never produce a passing score.
