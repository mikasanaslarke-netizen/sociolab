# Lesson Feedback Assistant — initial specification

## Purpose

Convert structured teacher notes about one or more lessons into a concise, professional feedback report in Russian.

The first version is intended for teacher review and editing. It must not publish or send reports automatically.

## Inputs

- Class identifier (for example, 10A).
- One or more lesson topics.
- Activities and concepts actually covered.
- Observed strengths and difficulties.
- Student participation notes, if supplied.
- Recommendations, if supplied.
- Optional length and tone settings.

## Output structure

1. Topics covered.
2. What the class worked on.
3. Observed progress and difficulties.
4. Recommendations for further work.
5. Active students, only when names or descriptions are explicitly supplied and appropriate to include.

## Rules

- Do not invent activities, achievements, difficulties, student names or participation.
- If several topics are supplied, cover them in one combined report unless the user requests separate reports.
- Distinguish observed facts from suggested next steps.
- Use a businesslike, moderately positive tone without exaggerated praise.
- Prefer concise wording and avoid repeating the same point.
- If the notes are insufficient for a factual statement, omit it or mark the information as not provided.
- Do not include sensitive personal information about students in sample data or public issues.

## Acceptance checks

A draft is acceptable when:

- Every factual statement is traceable to the supplied notes.
- All supplied topics are represented.
- No unsupported student-level claims appear.
- Recommendations follow from the stated difficulties or learning goals.
- The report is readable, editable and internally consistent.

## Example input (fictional)

- Class: 9A
- Topics: Social groups; Social status and roles
- Activities: Compared formal and informal groups; identified examples of status and social roles.
- Difficulty: Some students confused social status with social role.

## Example output (fictional)

The class examined social groups, social status and social roles. Students compared formal and informal groups and identified examples of statuses and roles in social interaction. A difficulty remained in distinguishing a person's social position from the expected behavior associated with that position. Further practice should focus on comparing the two concepts and applying them to short situations.

This example is illustrative and does not describe real students or a real lesson.
