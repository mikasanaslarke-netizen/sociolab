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
            item = re.sub(r"^(?:[-*•]\s*|\d+[.)]\s*)", "", part.strip()).strip()
            if item:
                topics.append(item)
    return list(dict.fromkeys(topics))


def _normalise_text(value: str) -> str:
    """Collapse whitespace without changing the teacher's wording."""
    return " ".join((value or "").split()).strip()


def _lower_first(value: str) -> str:
    """Lowercase the first character when embedding a supplied sentence in a clause."""
    value = _normalise_text(value)
    return value[:1].lower() + value[1:] if value else value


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
    additional_observations: str = "",
) -> str:
    """Build a coherent report using only facts supplied by the teacher.

    Multiple topic lines or semicolon-separated topics become one topic list.
    The report is narrative rather than a mechanical list of form labels.
    It does not invent classroom events, student results, or names.
    """
    class_name = _normalise_text(class_name)
    topic_list = _clean_topics(topics)

    if not class_name:
        raise ValueError("Необходимо указать класс.")
    if not topic_list:
        raise ValueError("Необходимо указать хотя бы одну тему.")

    quoted_topics = [f"«{topic}»" for topic in topic_list]
    if len(quoted_topics) == 1:
        topics_phrase = quoted_topics[0]
    elif len(quoted_topics) == 2:
        topics_phrase = " и ".join(quoted_topics)
    else:
        topics_phrase = ", ".join(quoted_topics[:-1]) + " и " + quoted_topics[-1]

    paragraphs = [
        (
            f"На уроке обществознания были рассмотрены темы {topics_phrase}."
        )
    ]

    activity_text = _sentence(activities)
    if activity_text:
        paragraphs.append(
            "В ходе занятия " + _lower_first(activity_text)
        )

    strengths_text = _sentence(strengths)
    if strengths_text:
        paragraphs.append(
            "Положительным результатом стало то, что "
            + _lower_first(strengths_text)
        )

    difficulties_text = _sentence(difficulties)
    if difficulties_text:
        paragraphs.append(
            "Вместе с тем " + _lower_first(difficulties_text)
        )

    recommendations_text = _sentence(recommendations)
    if recommendations_text:
        paragraphs.append(
            "Для закрепления материала рекомендуется "
            + _lower_first(recommendations_text)
        )

    observations_text = _sentence(additional_observations)
    if observations_text:
        paragraphs.append(observations_text)

    students = _clean_lines(active_students)
    if students:
        paragraphs.append(
            f"Активные участники занятия: {', '.join(students)}."
        )

    return (
        "Обратная связь по уроку обществознания\n\n"
        f"Класс: {class_name}\n\n"
        + "\n\n".join(paragraphs)
    )
