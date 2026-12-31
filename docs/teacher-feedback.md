# Lesson Feedback Assistant — specification

## Purpose

Convert teacher-provided notes about one or more social studies lessons into a concise, structured Russian-language feedback draft. The draft is for teacher review and editing; the application must not publish or send reports automatically.

## Inputs

- Class identifier.
- One or more lesson topics, one per line.
- Activities and concepts actually covered.
- Observed strengths and progress.
- Difficulties actually observed.
- Recommendations for further work.
- Active students, only when the teacher explicitly supplies the relevant names.

Optional fields may be left blank.

## Output

The generated draft contains:

1. Report title and class.
2. Topics covered.
3. What the class worked on, when supplied.
4. Observed strengths, when supplied.
5. Observed difficulties, when supplied.
6. Recommendations, when supplied.
7. Active students, only when explicitly supplied.

All optional sections are omitted when their input is empty.

## Core rules

- Every factual statement must be traceable to the supplied notes.
- Never invent attendance, participation, achievement, difficulty, student names or completed activities.
- Several topic lines represent one combined report, not separate reports.
- Preserve the teacher's meaning and wording; normalize whitespace and add terminal punctuation only when needed.
- Use a businesslike, moderately positive tone. Do not exaggerate praise.
- The suggested length is 150–180 words. This is a review target, not a reason to add filler or unsupported information.
- The output is a draft and must be reviewed by a teacher.
- Do not include personal or sensitive student data in public examples, tests, issues or pull requests.

## Privacy

The current prototype does not implement a report database or user accounts. A hosted deployment may still process submitted text on the hosting provider's infrastructure. The interface therefore warns users not to enter identifying student information. Any future storage, analytics or AI integration requires a separate privacy review and clear disclosure.

## Acceptance criteria

A change is acceptable when:

- all supplied topics appear in one report;
- blank optional fields produce no empty headings;
- supplied details are not altered in a way that changes their meaning;
- no names or student-level claims appear unless explicitly supplied;
- the report can be edited and downloaded;
- unit tests cover the changed behavior.
