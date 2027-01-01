import unittest

from sociolab.feedback import generate_feedback, word_count


class FeedbackGeneratorTests(unittest.TestCase):
    def test_combines_multiple_topics_into_one_report(self):
        report = generate_feedback(
            class_name="10П",
            topics="Гражданское общество\nПравовое государство",
        )
        self.assertIn(
            "темы «Гражданское общество» и «Правовое государство».",
            report,
        )
        self.assertEqual(report.count("Обратная связь"), 1)

    def test_splits_semicolon_separated_topics(self):
        report = generate_feedback(
            class_name="11Н",
            topics="Политическое сознание; Политическое поведение",
        )
        self.assertIn(
            "темы «Политическое сознание» и «Политическое поведение».",
            report,
        )

    def test_splits_bulleted_semicolon_separated_topics(self):
        report = generate_feedback(
            class_name="11Н",
            topics="- Политическое сознание; - Политическое поведение",
        )
        self.assertIn(
            "темы «Политическое сознание» и «Политическое поведение».",
            report,
        )

    def test_removes_duplicate_topics(self):
        report = generate_feedback(
            class_name="10П",
            topics="Правовое государство\nПравовое государство",
        )
        self.assertEqual(report.count("Правовое государство"), 1)

    def test_does_not_repeat_class_in_intro(self):
        report = generate_feedback(
            class_name="11Н",
            topics="Политическое сознание",
        )
        self.assertIn("Класс: 11Н", report)
        self.assertIn("На уроке обществознания были рассмотрены темы", report)
        self.assertNotIn("в классе 11Н", report)

    def test_omits_empty_optional_sections(self):
        report = generate_feedback(class_name="9А", topics="Социальные группы")
        self.assertNotIn("К результатам занятия", report)
        self.assertNotIn("рекомендуется:", report)
        self.assertNotIn("Активные участники занятия", report)

    def test_includes_teacher_supplied_facts_in_narrative(self):
        report = generate_feedback(
            class_name="11Н",
            topics="Политическое сознание; Политическое поведение",
            activities="Изучали уровни политического сознания и функции СМИ в политике",
            strengths="Ученики научились различать политические знания и политическое сознание",
            difficulties="Возникли затруднения при разграничении типов политической идеологии",
            recommendations="Повторить основные признаки либерализма, консерватизма и социализма",
        )
        for phrase in (
            "В ходе занятия изучали уровни политического сознания и функции СМИ в политике.",
            "Положительным результатом стало то, что ученики научились различать политические знания и политическое сознание.",
            "Вместе с тем возникли затруднения при разграничении типов политической идеологии.",
            "Для закрепления материала рекомендуется повторить основные признаки либерализма, консерватизма и социализма.",
        ):
            self.assertIn(phrase, report)
        self.assertNotIn("Темы:", report)
        self.assertNotIn("Что делали на уроке:", report)

    def test_includes_additional_observations(self):
        report = generate_feedback(
            class_name="9А",
            topics="Социальные группы",
            additional_observations="При обсуждении учащиеся приводили примеры социальных ролей",
        )
        self.assertIn(
            "При обсуждении учащиеся приводили примеры социальных ролей.",
            report,
        )

    def test_does_not_add_duplicate_terminal_punctuation(self):
        report = generate_feedback(
            class_name="9А",
            topics="Социальные группы",
            activities="Выполнили задания.",
        )
        self.assertIn("Выполнили задания.", report)
        self.assertNotIn("задания..", report)

    def test_cleans_bulleted_lines(self):
        report = generate_feedback(
            class_name="9А",
            topics="- Социальные группы\n- Социальные нормы",
            active_students="- Анна\n- Михаил",
        )
        self.assertIn(
            "темы «Социальные группы» и «Социальные нормы».",
            report,
        )
        self.assertIn("Активные участники занятия: Анна, Михаил.", report)
        self.assertNotIn("- Социальные", report)

    def test_includes_only_explicitly_supplied_student_names(self):
        report = generate_feedback(
            class_name="9А",
            topics="Социальные группы",
            active_students="Анна\nМихаил",
        )
        self.assertIn("Активные участники занятия: Анна, Михаил.", report)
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
        self.assertIn("Разобрали основные понятия.", report)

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
