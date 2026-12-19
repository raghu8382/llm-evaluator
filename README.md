# Llm Evaluator

Evaluate model responses against labeled examples using deterministic, explainable text metrics and an offline HTTP API.

## Quick start
Requires Python 3.11+.
```bash
python -m venv .venv
# Activate .venv for your operating system, then:
python -m pip install -r requirements.txt
python evaluator.py evaluations.jsonl
```

## Test
```bash
python -m unittest discover -v
```

All bundled data is synthetic. This is a starting-point open-source project;
no real-world deployment or adoption is claimed. AI-assisted implementation;
review the source and tests before relying on results.

## License
MIT (see LICENSE). Contributions welcome; see CONTRIBUTING.md.

## Architecture and usage
JSON Lines test cases → normalized word tokens → exact match, overlap F1 and
required-phrase checks → per-case JSON and aggregate scores.
Launch the optional API: `uvicorn api:app --reload` and open localhost:8000/docs.
Each example contains id, reference, prediction and optional required phrases.
Lexical metrics are deterministic but cannot establish factual correctness,
semantic equivalence, safety or overall model quality. Use reviewed test cases.
