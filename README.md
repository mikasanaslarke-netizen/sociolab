# SocioLab

[![Tests](https://github.com/mikasanaslarke-netizen/sociolab/actions/workflows/tests.yml/badge.svg)](https://github.com/mikasanaslarke-netizen/sociolab/actions/workflows/tests.yml)

**Open-source tools for Russian social studies teachers: evidence-based lesson feedback drafts, with OGE/EGE practice planned.**

[**Open live demo**](https://sociolab-social.streamlit.app/) · [Русская инструкция](README_RU.md) · [Field guide (Russian)](docs/field-guide.ru.md) · [Deployment guide](docs/deployment.md)

SocioLab is an independent, teacher-oriented open-source project. Its first module turns teacher-provided lesson notes into an editable Russian-language feedback draft.

**Try the public demo:** [sociolab-social.streamlit.app](https://sociolab-social.streamlit.app/)

> **Current status:** early public prototype, version 0.3.2. The project is not affiliated with or endorsed by FIPI, any examination authority, or an education ministry.

## Current module: Lesson Feedback Assistant

The Streamlit app supports these teacher inputs:

- class and one or more lesson topics (separate lines or semicolon-separated);
- lesson content and concepts actually covered;
- practical tasks completed by students;
- observed classroom participation and discussion;
- demonstrated strengths and progress;
- difficulties actually observed;
- recommendations for further work;
- additional factual observations.

The output:

- combines all topics into one report;
- removes duplicate surrounding quotation marks from topic names;
- omits optional fields that were left blank;
- uses neutral labels for practical work and participation instead of inserting extra subjects into teacher-provided text;
- warns when a likely learning outcome or difficulty is entered in the wrong field;
- removes a common accidental duplicate phrase in Russian student wording;
- lets the teacher edit and download the draft;
- displays the word count and flags drafts outside the suggested 150–180-word range.

The generator is deterministic: it formats the information entered by the teacher and does not call an AI service or send notes to a third-party language model. It must not invent student names, achievements, activities, difficulties, or classroom observations. The 150–180-word range is a target, not a reason to add filler. Short drafts should be expanded only with real details.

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

## Deploy

See [docs/deployment.md](docs/deployment.md) for Streamlit Community Cloud instructions. The hosted app is public, so use fictional or anonymized examples only. Do not enter identifiable student information.

## Run tests

```bash
python -m unittest discover -s tests -v
```

GitHub Actions runs syntax checks and the unit test suite on pushes and pull requests.

## Privacy and responsible use

- Treat every generated report as a draft that must be reviewed by a teacher.
- Do not enter student names, contact details, identifiable grades, health information, or confidential school records.
- A public or hosted deployment may process input on the hosting provider's infrastructure. Review the host's current privacy terms before entering any personal data.
- The application does not currently save reports to a database. This is not a guarantee about hosting-platform logs or infrastructure.

## Project principles

1. **Teacher in control.** The application drafts text; the teacher makes pedagogical decisions.
2. **No fabricated evidence.** Every factual statement must be traceable to teacher input.
3. **Transparent assessment.** Future scoring tools must expose their criteria and evidence.
4. **Privacy by design.** Public examples and tests use fictional or anonymized information.
5. **Small, testable releases.** Features are documented and tested before being described as complete.

## Roadmap

See [ROADMAP.md](ROADMAP.md) for planned work and [docs/teacher-feedback.md](docs/teacher-feedback.md) for the module specification.

## Contributing and feedback

Bug reports, feature requests, documentation improvements, and pull requests are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) first. The [pilot feedback issue](https://github.com/mikasanaslarke-netizen/sociolab/issues/4) is open to teachers who can test the app and share anonymized feedback.

Never include personal student data in issues or pull requests.

## License

MIT. See [LICENSE](LICENSE).
