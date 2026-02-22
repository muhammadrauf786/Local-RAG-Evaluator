# Python Custom RAG Evaluator (Local RAG Evaluator)

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
Retrieval-Augmented Generation (RAG) is prone to hallucinations. This standalone CLI tool acts as an "LLM-as-a-Judge". You provide a Question, the Retrieved Context, and the Generated Answer. The evaluator assigns numerical scores for **Faithfulness** (no hallucinations) and **Answer Relevance**, outputting the result in strict JSON.

## Features
- **LLM-as-a-Judge:** Uses OpenAI (or any compatible endpoint) to critically evaluate text.
- **Strict JSON Parsing:** Enforces structured output for easy integration into CI/CD pipelines.
- **Graceful Error Handling:** Defaults to a penalty score (0) if the LLM output is malformed, ensuring automated pipelines don't crash.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
Run the evaluator with sample text:
```bash
python src/rag_evaluator.py --question "What is the capital of France?" --context "Paris is the capital and most populous city of France." --answer "The capital of France is Paris."
```
