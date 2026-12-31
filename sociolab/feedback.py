"""Generate a structured lesson feedback draft from teacher-provided notes."""


def _clean_lines(value: str) -> list[str]:
    return [line.strip(" \t-•") for line in (value or "").splitlines() if line.strip(" \t-•")]


def _sentence(value: str) -> str:
    value = " ".join((value or "").split()).strip()
    if not value:
        return ""
    return value if value.endswith((".", "!", "?")) else value + "."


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
    """Return a Russian report using only facts supplied by the teacher.

    Multiple topics are combined into one report. Empty optional fields are omitted;
    the function never invents student names, achievements or lesson activities.
    """
    class_name = " ".join((class_name or "").split()).strip()
    topic_list = _clean_lines(topics)
    if not class_name:
        raise ValueError("Необходимо указать класс.")
    if not topic_list:
        raise ValueError("Необходимо указать хотя бы одну тему.")

    sections = [f"Обратная связь по уроку обществознания. Класс: {class_name}."]

    topic_text = ", ".join(topic_list)
    sections.append(f"На занятии рассмотрены следующие темы: {topic_text}.")

    activity_text = _sentence(activities)
    if activity_text:
        sections.append(activity_text)

    strength_text = _sentence(strengths)
    if strength_text:
        sections.append(f"К положительным результатам работы можно отнести: {strength_text}")

    difficulty_text = _sentence(difficulties)
    if difficulty_text:
        sections.append(f"В ходе изучения материала возникли следующие затруднения: {difficulty_text}")

    recommendation_text = _sentence(recommendations)
    if recommendation_text:
        sections.append(f"Для дальнейшей работы рекомендуется: {recommendation_text}")

    student_list = _clean_lines(active_students)
    if student_list:
        sections.append("Отмечены за активную работу: " + ", ".join(student_list) + ".")

    return "\n\n".join(sections)
