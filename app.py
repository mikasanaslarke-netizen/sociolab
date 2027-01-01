import re

import streamlit as st

from sociolab.feedback import generate_feedback, word_count

st.set_page_config(
    page_title="SocioLab — обратная связь",
    page_icon="📚",
    layout="centered",
)

st.title("SocioLab")
st.subheader("Помощник учителя: обратная связь по уроку")
st.caption("Версия 0.3.2 · контроль качества исходных формулировок")
st.write(
    "Заполните сведения о занятии. Чем конкретнее фактические наблюдения, "
    "тем содержательнее получится черновик. Пустые разделы будут пропущены."
)

with st.form("feedback_form"):
    class_name = st.text_input("Класс", placeholder="Например, 10П")
    topics = st.text_area(
        "Темы урока",
        placeholder="Политическое сознание\nПолитическое поведение",
        help="Каждую тему укажите с новой строки или отделите точкой с запятой. Несколько тем войдут в один общий отчёт.",
    )
    activities = st.text_area(
        "Что изучали и разбирали на уроке",
        placeholder="Изучали уровни политического сознания, разбирали сущность политической идеологии...",
    )
    tasks = st.text_area(
        "Какие задания выполняли ученики (необязательно)",
        placeholder="Сопоставляли признаки политических идеологий, анализировали ситуации, отвечали на вопросы...",
        help="Можно указать краткое описание или полное предложение. Текст будет выведен после метки «Практическая работа» без добавления новых подлежащих и действий.",
    )
    participation = st.text_area(
        "Как ученики участвовали в обсуждении и работе (необязательно)",
        placeholder="Отвечали на вопросы, аргументировали позицию, задавали уточняющие вопросы...",
        help="Можно указать краткое описание или полное предложение. Текст будет выведен после нейтральной метки, без автоматического добавления слов «учащиеся» или других подлежащих.",
    )
    strengths = st.text_area(
        "Успехи и сильные стороны",
        placeholder="Ученики научились различать..., смогли объяснить...",
    )
    difficulties = st.text_area(
        "Трудности",
        placeholder="При сравнении понятий возникли затруднения..., часть класса путала...",
    )
    recommendations = st.text_area(
        "Рекомендации",
        placeholder="Повторить основные признаки..., дополнительно отработать...",
    )
    additional_observations = st.text_area(
        "Дополнительные наблюдения (необязательно)",
        placeholder="Конкретные ответы, примеры, ход обсуждения или другие факты, не указанные выше.",
        help="Используйте это поле только для новых фактов, чтобы не дублировать уже введённую информацию.",
    )
    active_students = st.text_area(
        "Активные участники (необязательно, без ФИО)",
        placeholder="Например: несколько учеников; без имён и фамилий.",
        help="В публичной версии не указывайте имена, фамилии или другие сведения, позволяющие определить ребёнка.",
    )
    submitted = st.form_submit_button("Сформировать черновик", type="primary")

if submitted:
    if tasks.strip() and re.search(r"\\b(научились|смогли|умеют|освоили)\\b", tasks, re.IGNORECASE):
        st.warning(
            "Поле «Практические задания» похоже описывает результат обучения. "
            "Если это достижение учеников, перенесите его в поле «Успехи и сильные стороны»; "
            "в практических заданиях укажите, что именно делали учащиеся."
        )
    if participation.strip() and re.search(
        r"(затруднен|сложност|ошиб|путал|не смог)",
        participation,
        re.IGNORECASE,
    ):
        st.warning(
            "Поле «Участие в обсуждении» содержит признаки затруднений. "
            "Если вы описываете проблему, перенесите её в поле «Трудности», "
            "а здесь укажите наблюдаемое участие учеников."
        )

    st.session_state["generated_report"] = False
    try:
        report = generate_feedback(
            class_name=class_name,
            topics=topics,
            activities=activities,
            tasks=tasks,
            participation=participation,
            strengths=strengths,
            difficulties=difficulties,
            recommendations=recommendations,
            active_students=active_students,
            additional_observations=additional_observations,
        )
        st.session_state["generated_report"] = True
        st.session_state["editable_report"] = report
        st.session_state["missing_detail_fields"] = [
            label
            for value, label in (
                (tasks, "конкретные задания и действия учеников"),
                (participation, "наблюдения об участии класса"),
                (additional_observations, "дополнительные факты урока"),
            )
            if not value.strip()
        ]
    except ValueError as exc:
        st.error(str(exc))

if st.session_state.get("generated_report"):
    st.divider()
    st.subheader("Черновик обратной связи")
    edited = st.text_area(
        "Проверьте и при необходимости отредактируйте текст",
        height=420,
        key="editable_report",
    )

    count = word_count(edited)
    st.metric("Количество слов", count)
    if count < 150:
        suggestions = st.session_state.get("missing_detail_fields", [])
        message = (
            "Объём меньше ориентира 150–180 слов. Не увеличивайте текст общими "
            "фразами: добавляйте только конкретные сведения, которые действительно "
            "были на уроке."
        )
        if suggestions:
            message += " При наличии фактов можно дополнить: " + "; ".join(suggestions) + "."
        else:
            message += " Уточните уже внесённые наблюдения: какие именно действия, "
            message += "ответы, задания или ошибки вы видели."
        st.info(message)
    elif count > 180:
        st.info("Объём превышает 180 слов. Проверьте текст на повторы и второстепенные детали.")
    else:
        st.success("Объём соответствует ориентиру 150–180 слов.")

    st.download_button(
        "Скачать отчёт (.txt)",
        data=edited,
        file_name="lesson_feedback.txt",
        mime="text/plain",
    )

st.caption(
    "SocioLab — независимый проект на ранней стадии разработки. "
    "Текст формируется по шаблонам из введённых фактов, без внешней нейросети. "
    "Черновик требует проверки учителем. Не вводите ФИО, контактные данные "
    "или другие сведения, позволяющие идентифицировать учеников."
)
