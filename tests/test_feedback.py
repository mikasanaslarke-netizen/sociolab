import unittest

from sociolab.feedback import generate_feedback, word_count


class FeedbackGeneratorTests(unittest.TestCase):
    def test_combines_multiple_topics_into_one_report(self):
        report = generate_feedback(
            class_name="10П",
            topics="Гражданское общество\nПравовое государство",
        )
        self.assertIn("Темы: Гражданское общество, Правовое государство.", report)
        self.assertEqual(report.count("Обратная связь"), 1)

    def test_splits_semicolon_separated_topics(self):
        report = generate_feedback(
            class_name="11Н",
            topics="Политическое сознание; Политическое поведение",
        )
        self.assertIn(
            "Темы: Политическое сознание, Политическое поведение.",
            report,
        )

    def test_splits_bulleted_semicolon_separated_topics(self):
        report = generate_feedback(
            class_name="11Н",
            topics="- Политическое сознание; - Политическое поведение",
        )
        self.assertIn(
            "Темы: Политическое сознание, Политическое поведение.",
            report,
        )

    def test_removes_duplicate_topics(self):
        report = generate_feedback(
            class_name="10П",
            topics="Правовое государство\nПравовое государство",
        )
        self.assertEqual(report.count("Правовое государство"), 1)

    def test_includes_only_sections_with_teacher_input(self):
        report = generate_feedback(class_name="9А", topics="Социальные группы")
        self.assertNotIn("Что делали на уроке:", report)
        self.assertNotIn("Успехи и сильные стороны:", report)
        self.assertNotIn("Возникшие трудности:", report)
        self.assertNotIn("Рекомендации:", report)
        self.assertNotIn("Активные ученики:", report)

    def test_includes_supplied_sections(self):
        report = generate_feedback(
            class_name="11Н",
            topics="Политическое сознание\nПолитическое поведение",
            activities="Разобрали уровни политического сознания",
            strengths="Большинство учеников различает основные понятия",
            difficulties="Возникли затруднения при сравнении идеологий",
            recommendations="Повторить признаки основных идеологий",
        )
        for phrase in (
            "Разобрали уровни политического сознания.",
            "Большинство учеников различает основные понятия.",
            "Возникли затруднения при сравнении идеологий.",
            "Повторить признаки основных идеологий.",
        ):
            self.assertIn(phrase, report)

    def test_does_not_add_duplicate_terminal_punctuation(self):
        report = generate_feedback(
            class_name="9А",
            topics="Социальные группы",
            activities="Выполнили задания.",
        )
        self.assertIn("Что делали на уроке: Выполнили задания.", report)
        self.assertNotIn("задания..", report)

    def test_cleans_bulleted_lines(self):
        report = generate_feedback(
            class_name="9А",
            topics="- Социальные группы\n- Социальные нормы",
            active_students="- Анна\n- Михаил",
        )
        self.assertIn("Темы: Социальные группы, Социальные нормы.", report)
        self.assertIn("Активные ученики: Анна, Михаил.", report)
        self.assertNotIn("- Социальные", report)

    def test_includes_only_explicitly_supplied_student_names(self):
        report = generate_feedback(
            class_name="9А",
            topics="Социальные группы",
            active_students="Анна\nМихаил",
        )
        self.assertIn("Активные ученики: Анна, Михаил.", report)
        self.assertNotIn("Иванов", report)
        self.assertNotIn("Петров", report)

    def test_does_not_invent_names_or_achievements(self):
        report = generate_feedback(class_name="9А", topics="Социальные группы")
        self.assertNotIn("Иванов", report)
        self.assertNotIn("Петров", report)
        self.assertNotIn("успешно освоили", report)

    def test_normalises_whitespace(self):
        report = generate_feedback(
            class_name="  10П  ",
            topics="  Гражданское общество  ",
            activities="\nРазобрали   основные понятия.\n",
        )
        self.assertIn("Класс: 10П", report)
        self.assertIn("Что делали на уроке: Разобрали основные понятия.", report)

    def test_requires_class(self):
        with self.assertRaisesRegex(ValueError, "класс"):
            generate_feedback(class_name=" ", topics="Социальные группы")

    def test_requires_at_least_one_topic(self):
        with self.assertRaisesRegex(ValueError, "тему"):
            generate_feedback(class_name="9А", topics=" \n ")

    def test_word_count_supports_russian_text(self):
        self.assertEqual(word_count("Обществознание — важный предмет для 10 класса."), 6)


if __name__ == "__main__":
    unittest.main()
