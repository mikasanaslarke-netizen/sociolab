import streamlit as st

from sociolab.feedback import generate_feedback, word_count

st.set_page_config(
    page_title="SocioLab — обратная связь",
    page_icon="📚",
    layout="centered",
)

st.title("SocioLab")
st.subheader("Помощник учителя: обратная связь по уроку")
st.caption("Версия 0.2.1 · улучшенный текст отчёта")
st.write(
    "Заполните сведения о занятии. Приложение соберёт редактируемый черновик "
    "из предоставленных вами фактов."
)

with st.form("feedback_form"):
    class_name = st.text_input("Класс", placeholder="Например, 10П")
    topics = st.text_area(
        "Темы урока",
        placeholder="Политическое сознание\nПолитическое поведение",
        help="Каждую тему укажите с новой строки или отделите точкой с запятой. Несколько тем войдут в один общий отчёт.",
    )
    activities = st.text_area(
        "Что делали на уроке",
        placeholder="Какие понятия разбирали, какие задания и формы работы использовали?",
    )
    strengths = st.text_area(
        "Успехи и сильные стороны",
        placeholder="Укажите только результаты, которые действительно наблюдали.",
    )
    difficulties = st.text_area(
        "Трудности",
        placeholder="Какие вопросы или задания вызвали затруднения?",
    )
    recommendations = st.text_area(
        "Рекомендации",
        placeholder="Что следует повторить или дополнительно отработать?",
    )
    active_students = st.text_area(
        "Активные ученики (необязательно)",
        placeholder="Укажите имена только при необходимости и наличии оснований.",
    )
    additional_observations = st.text_area(
        "Дополнительные наблюдения (необязательно)",
        placeholder="Конкретные ответы, примеры, ход обсуждения или другие факты урока.",
        help="Добавляйте только то, что действительно наблюдали на занятии.",
    )
    submitted = st.form_submit_button("Сформировать черновик", type="primary")

if submitted:
    st.session_state["generated_report"] = False
    try:
        report = generate_feedback(
            class_name=class_name,
            topics=topics,
            activities=activities,
            strengths=strengths,
            difficulties=difficulties,
            recommendations=recommendations,
            active_students=active_students,
            additional_observations=additional_observations,
        )
        st.session_state["generated_report"] = True
        st.session_state["editable_report"] = report
    except ValueError as exc:
        st.error(str(exc))

if st.session_state.get("generated_report"):
    st.divider()
    st.subheader("Черновик обратной связи")
    edited = st.text_area(
        "Проверьте и при необходимости отредактируйте текст",
        height=360,
        key="editable_report",
    )

    count = word_count(edited)
    st.metric("Количество слов", count)
    if count < 150:
        st.info(
            "Объём меньше 150 слов. Добавьте конкретные сведения: какие задания выполняли, "
            "как отвечали ученики, какие ошибки или примеры наблюдались. Приложение не будет "
            "увеличивать текст вымышленными деталями."
        )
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
    "Черновик требует проверки учителем. Не вводите сведения, позволяющие "
    "идентифицировать учеников, особенно в публично размещённой версии приложения."
)
