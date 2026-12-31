# SocioLab

[![Tests](https://github.com/mikasanaslarke-netizen/sociolab/actions/workflows/tests.yml/badge.svg)](https://github.com/mikasanaslarke-netizen/sociolab/actions/workflows/tests.yml)

**Open-source educational tools for social studies teachers and students preparing for Russian OGE and EGE exams.**

[Русская инструкция](README_RU.md) · [Deployment guide](docs/deployment.md)

SocioLab is an independent, teacher-oriented project. Its first module helps teachers turn lesson notes into a consistent, editable feedback draft without inventing evidence about students or classroom activities.

> Status: early prototype. The project is not affiliated with or endorsed by any examination authority or education ministry.

## Current module: Lesson Feedback Assistant

The Russian-language Streamlit application:

- combines multiple lesson topics into one report;
- organizes teacher-provided information into clear sections;
- omits optional sections when no information was supplied;
- never invents student names, achievements, activities or difficulties;
- lets the teacher edit and download the draft;
- displays a word count and flags reports outside the suggested 150–180-word range without padding them with invented content.

The generator is deterministic: it formats the information entered by the teacher and does not call an AI service or send data to a third-party language model.

## Run locally

Requires Python 3.10 or newer.

```bash
git clone https://github.com/mikasanaslarke-netizen/sociolab.git
cd sociolab
python -m venv .venv
```

Activate the virtual environment, then install and run:

```bash
pip install -r requirements.txt
streamlit run app.py
```

Open the local URL printed by Streamlit.

## Deploy a public demo

See [docs/deployment.md](docs/deployment.md) for deployment instructions for Streamlit Community Cloud. The hosted app is public, so do not enter identifiable student information.

## Run tests

```bash
python -m unittest discover -s tests -v
```

GitHub Actions runs the unit test suite on pushes and pull requests.

## Privacy and responsible use

- Treat every generated report as a draft that must be reviewed by a teacher.
- Do not enter student names or other identifying information unless there is a clear, lawful and appropriate reason.
- A public or hosted deployment may process input on the hosting provider's infrastructure. Review the host's privacy terms before entering any personal data.
- The application does not currently save reports to a database. This should not be interpreted as a guarantee about the hosting platform's logs or infrastructure.

## Project principles

1. **Teacher in control.** The application drafts text; the teacher makes pedagogical decisions.
2. **No fabricated evidence.** Every factual statement must be traceable to teacher input.
3. **Transparent assessment.** Future scoring tools must expose their criteria and evidence.
4. **Privacy by design.** Public examples and tests must use fictional or anonymized information.
5. **Small, testable releases.** Features are documented and tested before being described as complete.

## Roadmap

See [ROADMAP.md](ROADMAP.md) for planned work, [docs/teacher-feedback.md](docs/teacher-feedback.md) for the module specification, and [docs/examples.md](docs/examples.md) for a fictional input/output example.

## Contributing

Bug reports, feature requests, documentation improvements and pull requests are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before contributing. Please do not include personal student data in issues or pull requests.

## License

MIT. See [LICENSE](LICENSE).
