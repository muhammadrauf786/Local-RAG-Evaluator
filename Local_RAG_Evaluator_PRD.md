# Product Requirements Document (PRD)

**Project Title:** Python Custom RAG Evaluator (Local RAG Evaluator)
**Category:** Python & Go - Advanced AI & Custom Engines
**Target Audience:** AI Quality Assurance Engineers, Data Scientists.

## 1. Executive Summary & Objective
Retrieval-Augmented Generation (RAG) systems are notorious for hallucination. To trust a RAG system, you must evaluate it. This project builds a standalone evaluator that takes a Question, the Generated Answer, and the Retrieved Context, and uses an LLM-as-a-judge to score the answer on Faithfulness (hallucinations) and Answer Relevance.

## 2. Core Features & Capabilities
- **Faithfulness Scoring:** Checks if the generated answer is strictly supported by the retrieved context.
- **Relevance Scoring:** Checks if the generated answer actually addresses the user's question.
- **LLM-as-a-Judge:** Uses structured prompting to force the LLM to output numerical scores and a reasoning string.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Key Libraries:** `openai`, `argparse`, `json`

### 3.1 Required Directory Structure
```text
Local_RAG_Evaluator/
├── Local_RAG_Evaluator_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   └── rag_evaluator.py
└── tests/
    └── test_rag_evaluator.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** AI Evaluation & Testing.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Initial setup for Local RAG Evaluator`.
  - **Commit 2:** Message: `Add LLM-as-a-judge prompting templates`.
  - **Commit 3:** Message: `Implement JSON output parsing for scores`.

## 5. Security & Edge Cases
- **JSON Parsing Errors:** If the evaluator LLM fails to return valid JSON, the script must gracefully catch the `json.JSONDecodeError` and assign a default penalty score instead of crashing the evaluation pipeline.
