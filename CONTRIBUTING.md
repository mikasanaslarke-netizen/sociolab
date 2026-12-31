# Contributing to SocioLab

Thank you for helping improve practical, transparent tools for social studies education.

## Before opening an issue

- Search existing issues for duplicates.
- Describe one problem or proposal per issue.
- Include steps to reproduce bugs and expected behavior.
- Use fictional or anonymized data only. Never upload identifiable student information.

## Pull requests

1. Create a focused branch from `main`.
2. Explain the problem and the intended change.
3. Add or update tests for behavior changes.
4. Run `python -m unittest discover -s tests -v`.
5. Update documentation when behavior or setup instructions change.
6. Open a pull request and describe any limitations.

## Project standards

- Prefer small, readable changes.
- Keep the user interface in Russian unless a feature requires otherwise.
- Do not add a dependency without a clear reason.
- Do not introduce external AI calls, analytics, storage or telemetry without documenting the data flow and privacy implications.
- Do not invent educational facts, official requirements or examination criteria.
- Separate observed evidence from recommendations and interpretation.

## Development setup

```bash
python -m venv .venv
pip install -r requirements.txt
streamlit run app.py
python -m unittest discover -s tests -v
```
