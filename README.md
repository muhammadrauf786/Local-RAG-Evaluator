# Local RAG Evaluator: LLM Judge for Faithfulness and Relevance

A small Python command line evaluator for retrieval augmented generation: pass a question, the retrieved context, and the generated answer, and an LLM judge scores faithfulness and answer relevance from 0 to 10 with reasoning.

Full write-up: https://muhammadrauf.com/rag-evaluation-llm-judge-faithfulness-relevance/

## Scope, read first

This is a readable sketch of the LLM as a judge pattern, not a pipeline quality gate as shipped. If the openai package is not installed, the code returns a mock perfect score of 10 and 10, even for a wrong answer, and the command line exits with status 0. Scores from the judge are not validated for range, type, or missing keys. Context and answer text are interpolated raw into the judge prompt, so untrusted retrieved text can try to talk the judge into full marks. Fix the defaults before gating anything on this.

## Features

- Faithfulness score: is the answer supported by the retrieved context
- Answer relevance score: does the answer address the question
- Structured JSON verdict requested from the judge, with reasoning
- Malformed judge JSON becomes a penalty score of zero instead of a crash
- Python 3.9+, single dependency: openai

## Installation

```bash
git clone https://github.com/muhammadrauf786/Local-RAG-Evaluator.git
cd Local-RAG-Evaluator
pip install -r requirements.txt
export OPENAI_API_KEY=your_key_here
python src/rag_evaluator.py --question "What is the capital of France?" --context "Paris is the capital and most populous city of France." --answer "The capital of France is Paris."
```

## Usage

Run the wrong answer test first in your real environment: context saying Paris, answer saying London. If you see 10 out of 10, the openai package is missing and you are looking at the mock path. Then check a faithful answer, an invented answer, and an off topic answer, and confirm the scores separate them before trusting any threshold.

## Testing

```bash
python -m unittest discover -s tests -v
```

The single test checks that the module imports and exposes evaluate_rag. It passed on 2026-12-27 in an environment without the openai package, which is also how the mock perfect score was verified. There are no tests for the penalty, missing key, or validation paths yet.

## Limitations

- Missing openai package returns mock 10 and 10, exit status 0: fail open, dangerous as a gate
- Missing API key returns 0 and 0, also exit status 0
- Judge scores are not validated: out of range, string, or missing values pass through
- Context and answer are interpolated raw into the judge prompt: prompt injection surface
- Model is hardcoded, no temperature, timeout, retry, or configuration
- API errors exit the process from inside the library function
- Command line prints a decorated report, not JSON, despite the CI description
- No dataset or batch mode, no aggregate report, no retriever side metrics such as context precision or recall
- requirements.txt does not pin the openai version, and the code mixes module level api_key with the newer chat completions call

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Failing closed on a missing judge, validating scores, and fake judge tests are the cleanest first contributions.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related LLM and AI automation work: https://muhammadrauf.com/ai-solutions/
