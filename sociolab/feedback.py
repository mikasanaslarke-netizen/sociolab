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


def _strip_topic_quotes(value: str) -> str:
    """Remove one matching pair of outer quotes before formatting the topic."""
    value = value.strip()
    quote_pairs = (("«", "»"), ("“", "”"), ("„", "“"), ("‘", "’"), ('"', '"'), ("'", "'"))
    for left, right in quote_pairs:
        if value.startswith(left) and value.endswith(right) and len(value) >= 2:
            return value[len(left):len(value) - len(right)].strip()
    return value


def _clean_topics(value: str) -> list[str]:
    """Split topics on new lines or semicolons, normalize quotes and remove duplicates."""
    topics: list[str] = []
    for line in (value or "").splitlines():
        for part in line.split(";"):
            item = re.sub(r"^(?:[-*•]\s*|\d+[.)]\s*)", "", part.strip()).strip()
            item = _strip_topic_quotes(item)
            if item:
                topics.append(item)
    return list(dict.fromkeys(topics))


def _normalise_text(value: str) -> str:
    """Collapse whitespace without changing the teacher's wording."""
    return " ".join((value or "").split()).strip()


def _lower_first(value: str) -> str:
    """Lowercase a sentence's first letter when it is embedded in a clause.

    Keep initialisms such as СМИ, ЕГЭ and ОГЭ capitalised.
    """
    value = _normalise_text(value)
    if not value or (len(value) > 1 and value[1].isupper()):
        return value
    return value[:1].lower() + value[1:]


def _normalize_repeated_student_subject(value: str) -> str:
    """Remove the common accidental duplication 'учащиеся ученики'."""
    value = _normalise_text(value)
    pattern = re.compile(r"\\b(учащиеся)\\s+(ученики)\\b", re.IGNORECASE)

    def replace(match: re.Match[str]) -> str:
        return "Ученики" if match.group(0)[:1].isupper() else "ученики"

    return pattern.sub(replace, value)


def _sentence(value: str) -> str:
    """Add terminal punctuation only when the supplied text has none."""
    value = _normalise_text(value)
    if not value or value.endswith((".", "!", "?", "…")):
        return value
    return value + "."


def word_count(value: str) -> int:
    """Count words in Russian or English text."""
    return len(
        re.findall(
            r"[A-Za-zА-Яа-яЁё0-9]+(?:[-’'][A-Za-zА-Яа-яЁё0-9]+)*",
            value or "",
        )
    )


def generate_feedback(
    *,
    class_name: str,
    topics: str,
    activities: str = "",
    tasks: str = "",
    participation: str = "",
    strengths: str = "",
    difficulties: str = "",
    recommendations: str = "",
    active_students: str = "",
    additional_observations: str = "",
) -> str:
    """Build a coherent report using only facts supplied by the teacher.

    Several topic lines or semicolon-separated topics become one topic list.
    More detailed fields describe lesson content, practical tasks and class
    participation. The report does not invent classroom events, results or names.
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
        f"На уроке обществознания были рассмотрены темы {topics_phrase}."
    ]

    activity_text = _sentence(_normalize_repeated_student_subject(activities))
    if activity_text:
        paragraphs.append("В ходе занятия " + _lower_first(activity_text))

    tasks_text = _sentence(_normalize_repeated_student_subject(tasks))
    if tasks_text:
        # Keep the teacher's sentence intact. A neutral label accepts either a
        # complete sentence or a concise description without forcing grammar.
        paragraphs.append("Практическая работа: " + tasks_text)

    participation_text = _sentence(_normalize_repeated_student_subject(participation))
    if participation_text:
        paragraphs.append("Обсуждение и участие: " + participation_text)

    strengths_text = _sentence(_normalize_repeated_student_subject(strengths))
    if strengths_text:
        paragraphs.append(
            "Положительным результатом стало то, что "
            + _lower_first(strengths_text)
        )

    difficulties_text = _sentence(_normalize_repeated_student_subject(difficulties))
    if difficulties_text:
        paragraphs.append("Вместе с тем " + _lower_first(difficulties_text))

    recommendations_text = _sentence(_normalize_repeated_student_subject(recommendations))
    if recommendations_text:
        paragraphs.append(
            "Для дальнейшей работы рекомендуется "
            + _lower_first(recommendations_text)
        )

    observations_text = _sentence(_normalize_repeated_student_subject(additional_observations))
    if observations_text:
        paragraphs.append(
            "Дополнительно можно отметить, что "
            + _lower_first(observations_text)
        )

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
