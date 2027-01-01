"""Generate factual lesson-feedback drafts from teacher-provided notes."""

from __future__ import annotations

import re


def _clean_lines(value: str) -> list[str]:
    """Split a multiline field into clean, non-empty items."""
    items: list[str] = []
    for line in (value or "").splitlines():
        item = re.sub(r"^(?:[-*•]\s*|\d+[.)]\s*)", "", line.strip()).strip()
        if item:
            items.append(item)
    return items


def _clean_topics(value: str) -> list[str]:
    """Split topics on new lines or semicolons and remove duplicates."""
    topics: list[str] = []
    for line in (value or "").splitlines():
        for part in line.split(";"):
            item = re.sub(r"^(?:[-*•]\\s*|\\d+[.)]\\s*)", "", part.strip()).strip()
            if item:
                topics.append(item)
    return list(dict.fromkeys(topics))


def _normalise_text(value: str) -> str:
    """Collapse whitespace without changing the teacher's wording."""
    return " ".join((value or "").split()).strip()


def _sentence(value: str) -> str:
    """Add terminal punctuation only when the supplied text has none."""
    value = _normalise_text(value)
    if not value or value.endswith((".", "!", "?", "…")):
        return value
    return value + "."


def word_count(value: str) -> int:
    """Count words in Russian or English text."""
    return len(re.findall(r"[A-Za-zА-Яа-яЁё0-9]+(?:[-’'][A-Za-zА-Яа-яЁё0-9]+)*", value or ""))


def generate_feedback(
    *,
    class_name: str,
    topics: str,
    activities: str = "",
    strengths: str = "",
    difficulties: str = "",
    recommendations: str = "",
    active_students: str = "",
) -> str:
    """Build one editable report using only facts provided by the teacher.

    Multiple topic lines are combined into one report. Empty optional fields are
    omitted. The function does not infer student performance or invent details.
    """
    class_name = _normalise_text(class_name)
    topic_list = _clean_topics(topics)

    if not class_name:
        raise ValueError("Необходимо указать класс.")
    if not topic_list:
        raise ValueError("Необходимо указать хотя бы одну тему.")

    sections = [
        "Обратная связь по уроку обществознания",
        f"Класс: {class_name}",
        f"Темы: {', '.join(topic_list)}.",
    ]

    optional_sections = (
        ("Что делали на уроке", activities),
        ("Успехи и сильные стороны", strengths),
        ("Возникшие трудности", difficulties),
        ("Рекомендации", recommendations),
    )
    for heading, value in optional_sections:
        text = _sentence(value)
        if text:
            sections.append(f"{heading}: {text}")

    students = _clean_lines(active_students)
    if students:
        sections.append(f"Активные ученики: {', '.join(students)}.")

    return "\n\n".join(sections)
