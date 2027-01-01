# Roadmap

This roadmap separates shipped functionality from planned work. Priorities may change based on teacher feedback and validation.

## Phase 1 — Project foundation

- [x] Create a public repository and add an open-source license.
- [x] Document project goals, principles and limitations.
- [x] Add an initial module specification.
- [x] Add automated unit tests and a GitHub Actions workflow.
- [x] Add contribution and security reporting guidance.

## Phase 2 — Lesson Feedback Assistant

- [x] Build a Russian-language Streamlit interface.
- [x] Combine multiple lesson topics into one report.
- [x] Accept newline- and semicolon-separated topics.
- [x] Normalize topic quotation marks and remove duplicate topics.
- [x] Add separate inputs for lesson content, practical tasks, participation, strengths, difficulties and recommendations.
- [x] Omit optional sections when no teacher input is provided.
- [x] Prevent the generator from inventing names, achievements or activities.
- [x] Allow the teacher to edit and download the draft.
- [x] Show the report word count and flag text outside the 150–180-word target.
- [x] Deploy a public Streamlit prototype.
- [ ] Validate the draft format across multiple independent teacher workflows.
- [ ] Gather and document external teacher feedback.
- [ ] Improve the interface based on pilot feedback.

## Phase 3 — OGE/EGE practice tools

- [ ] Define supported task formats using current public examination specifications.
- [ ] Build topic-based practice generation.
- [ ] Add answer keys and explanations with source references.
- [ ] Review every released task against the relevant current specification.

## Phase 4 — Assessment support

- [ ] Represent assessment criteria as explicit, versioned rubrics.
- [ ] Link each suggested score to evidence in the student's response.
- [ ] Flag uncertain cases for teacher review.
- [ ] Test consistency on representative anonymized answers.

## Phase 5 — Release and community

- [ ] Publish versioned GitHub releases after validation.
- [ ] Collect independent teacher feedback.
- [ ] Triage issues and review external pull requests.
- [ ] Publish a changelog for every release.
- [ ] Document real adoption and usage signals where available.

## Non-goals

- Replacing the teacher's professional judgment.
- Making autonomous high-stakes decisions about students.
- Claiming official endorsement or affiliation with examination authorities.
- Generating factual claims about a class without supporting teacher input.
- Inflating usage metrics or presenting automated commits as evidence of external community adoption.
