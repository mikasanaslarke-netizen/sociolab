# Roadmap

This roadmap distinguishes shipped functionality from planned work. Priorities may change based on teacher feedback and testing.

## Phase 1 — Project foundation

- [x] Create a public repository and add an open-source license.
- [x] Document project goals, principles and limitations.
- [x] Add an initial module specification.
- [x] Add automated unit tests and a GitHub Actions workflow.
- [x] Add contribution and security reporting guidance.

## Phase 2 — Lesson Feedback Assistant

- [x] Build a Russian-language Streamlit interface.
- [x] Combine multiple lesson topics into one report.
- [x] Omit optional sections when no teacher input is provided.
- [x] Prevent the generator from inventing names, achievements or activities.
- [x] Allow the teacher to edit and download the draft.
- [x] Show the report word count and flag text outside the 150–180-word target.
- [ ] Validate the draft format against multiple real teacher workflows using anonymized inputs.
- [ ] Publish a hosted demo after reviewing hosting and privacy implications.
- [ ] Gather and document feedback from external teachers.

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

- [ ] Publish versioned releases after validation.
- [ ] Collect independent teacher feedback.
- [ ] Resolve issues and review external pull requests.
- [ ] Publish a changelog for each release.

## Non-goals

- Replacing the teacher's professional judgment.
- Making autonomous high-stakes decisions about students.
- Claiming official endorsement or affiliation with examination authorities.
- Generating factual claims about a class without supporting teacher input.
