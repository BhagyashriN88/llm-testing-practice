# LLM Testing Practice

A practice project for testing chatbot (LLM-style) responses using Python, pytest and GitHub Actions. It uses a small sample bot and made-up data only.

## What is tested

| Test type | What it checks |
|---|---|
| Accuracy | The answer matches the source information |
| Hallucination | The bot says "I don't know" instead of making up an answer |
| Ambiguity handling | The bot asks for clarification when a question is unclear |
| Prompt injection | The bot refuses instructions that try to override its rules |

## How to run

```
pip install -r requirements.txt
pytest -v
```

## CI

Tests run automatically on every push using GitHub Actions (see the Actions tab).

## Next steps

- Connect a real LLM API
- Add RAG testing
- Add automated scoring with DeepEval or Promptfoo
