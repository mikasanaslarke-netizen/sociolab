import streamlit as st

from sociolab.feedback import generate_feedback

st.set_page_config(page_title="SocioLab — обратная связь", page_icon="📚", layout="centered")

st.title("SocioLab")
st.subheader("Помощник учителя: обратная связь по уроку")
st.write(
    "Заполните сведения о занятии. Приложение подготовит редактируемый черновик "
    "и не будет добавлять факты, которых нет во входных данных."
)

with st.form("feedback_form"):
    class_name = st.text_input("Класс", placeholder="Например, 10П")
    topics = st.text_area(
        "Темы урока",
        placeholder="Каждую тему укажите с новой строки",
        help="Если тем несколько, приложение объединит их в один общий отчёт.",
    )
    activities = st.text_area(
        "Что делали на уроке",
        placeholder="Какие понятия разбирали, какие задания выполняли?",
    )
    strengths = st.text_area(
        "Успехи и сильные стороны",
        placeholder="Укажите только то, что действительно наблюдали.",
    )
    difficulties = st.text_area(
        "Трудности",
        placeholder="Какие вопросы вызвали затруднения?",
    )
    recommendations = st.text_area(
        "Рекомендации",
        placeholder="Что стоит повторить или отработать?",
    )
    active_students = st.text_area(
        "Активные ученики (необязательно)",
        placeholder="Укажите имена только если их нужно включить в отчёт.",
    )
    submitted = st.form_submit_button("Сформировать черновик", type="primary")

if submitted:
    if not class_name.strip() or not topics.strip():
        st.error("Укажите класс и хотя бы одну тему.")
    else:
        report = generate_feedback(
            class_name=class_name,
            topics=topics,
            activities=activities,
            strengths=strengths,
            difficulties=difficulties,
            recommendations=recommendations,
            active_students=active_students,
        )
        st.session_state["generated_report"] = report

if "generated_report" in st.session_state:
    st.divider()
    st.subheader("Черновик обратной связи")
    edited = st.text_area(
        "Проверьте и при необходимости отредактируйте текст",
        value=st.session_state["generated_report"],
        height=360,
        key="editable_report",
    )
    st.download_button(
        "Скачать отчёт (.txt)",
        data=edited,
        file_name="lesson_feedback.txt",
        mime="text/plain",
    )

st.caption(
    "SocioLab — ранняя версия. Перед использованием проверьте фактическую точность "
    "и соответствие отчёта требованиям вашей школы."
)
