# Lesson Feedback Assistant — specification

## Purpose

Convert teacher-provided notes about one or more social studies lessons into a coherent Russian-language feedback draft. The draft is for teacher review and editing; the application must not publish or send reports automatically.

## Inputs

- Class identifier.
- One or more lesson topics, one per line or separated by semicolons; surrounding quotation marks are normalized.
- Lesson content and concepts actually covered.
- Practical tasks students actually completed.
- Observed classroom participation and discussion.
- Observed strengths and progress.
- Difficulties actually observed.
- Recommendations for further work.
- Additional factual observations not already entered in another field.
- An optional anonymized note about active participants.

Optional fields may be left blank.

## Output

The generated draft contains:

1. Report title and class.
2. All lesson topics in one combined introduction.
3. Lesson content, when supplied.
4. Practical tasks and observed participation, when supplied.
5. Observed strengths, when supplied.
6. Observed difficulties, when supplied.
7. Recommendations, when supplied.
8. Additional observations and anonymized participation notes, when supplied.

All optional sections are omitted when their input is empty. Practical work and participation use neutral labels; the generator does not insert an extra grammatical subject into text provided by the teacher.

## Core rules

- Every factual statement must be traceable to the supplied notes.
- Never invent attendance, participation, achievement, difficulty, student names or completed activities.
- Several topic lines represent one combined report, not separate reports.
- Normalize whitespace and topic quotation marks; add terminal punctuation only when needed.
- Preserve the teacher's meaning; do not silently change the grammar or subject of a supplied statement.
- Use a businesslike, moderately positive tone. Do not exaggerate praise.
- The suggested length is 150–180 words. This is a review target, not a reason to add filler or unsupported information.
- When the draft is short, the interface should suggest useful kinds of factual detail to add; it must not pad the report.
- The report can be edited and downloaded as plain text.
- The output is a draft and must be reviewed by a teacher.
- Do not include personal or sensitive student data in public examples, tests, issues or pull requests.

## Privacy

The current prototype does not implement a report database or user accounts. A hosted deployment may still process submitted text on the hosting provider's infrastructure. The interface therefore warns users not to enter identifying student information. Any future storage, analytics or AI integration requires a separate privacy review and clear disclosure.

## Acceptance criteria

A change is acceptable when:

- all supplied topics appear in one report;
- topics are not wrapped in duplicated quotation marks;
- blank optional fields produce no empty sections;
- practical-task and participation labels do not duplicate user-supplied subjects;
- supplied details are not altered in a way that changes their meaning;
- no names or student-level claims appear unless explicitly supplied;
- detailed, sufficiently rich input can produce a 150–180-word report without filler;
- short input remains short and triggers useful guidance rather than fabricated detail;
- the report can be edited and downloaded;
- unit tests cover the changed behavior.
