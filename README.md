# SocioLab

**Open-source educational tools for social studies teachers and students preparing for Russian OGE and EGE exams.**

SocioLab is an independent project exploring practical, transparent and teacher-oriented tools for social studies education. The initial focus is on reducing repetitive teacher workload while keeping educational decisions under the teacher's control.

## Current prototype: Lesson Feedback Assistant

The first prototype is a Russian-language Streamlit application. A teacher enters lesson topics and notes; the app produces an editable feedback draft.

### Features

- Combines multiple lesson topics into one report.
- Uses only information entered by the teacher.
- Omits optional sections when no information is provided.
- Does not invent student names, achievements or lesson activities.
- Allows the teacher to edit and download the generated text.

### Run locally

Requires Python 3.10 or newer.

```bash
python -m venv .venv
```

Activate the environment, then install dependencies:

```bash
pip install -r requirements.txt
streamlit run app.py
```

Open the local address printed by Streamlit in your browser.

### Run tests

```bash
python -m unittest discover -s tests -v
```

## Project goals

- Help teachers prepare and adapt exam-practice materials.
- Support structured assessment of student responses using published criteria.
- Generate concise, consistent lesson feedback from teacher-provided notes.
- Keep generated content editable and make assumptions visible.
- Provide documentation in English while prioritizing a Russian-language user experience.

## Principles

1. **Teacher in control.** Generated content is a draft, not an automatic pedagogical decision.
2. **No fabricated evidence.** The tool must not invent student performance, attendance, participation or lesson activities.
3. **Transparent criteria.** Assessment support should show the criteria used and distinguish evidence from inference.
4. **Privacy by design.** Do not enter personal student data unless a future version provides an appropriate, documented privacy model.
5. **Small, testable releases.** Each feature should have clear inputs, outputs and examples before being described as complete.

## Planned modules

See [ROADMAP.md](ROADMAP.md) for planned milestones and [docs/teacher-feedback.md](docs/teacher-feedback.md) for the initial module specification.

## Contributing

Issues, suggestions and pull requests are welcome. Please describe the problem, expected behavior and, where possible, a reproducible example.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
