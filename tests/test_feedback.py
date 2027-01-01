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

    def test_normalizes_topics_that_already_have_outer_quotes(self):
        report = generate_feedback(
            class_name="11Н",
            topics="«Политическое сознание»; «Политическое поведение»",
        )
        self.assertIn(
            "темы «Политическое сознание» и «Политическое поведение».",
            report,
        )
        self.assertNotIn("««", report)
        self.assertNotIn("»»", report)

    def test_removes_accidental_repeated_student_subject(self):
        report = generate_feedback(
            class_name="11Н",
            topics="Политическое поведение",
            tasks="учащиеся ученики научились различать политические знания",
        )
        self.assertIn(
            "Практическая работа: ученики научились различать политические знания.",
            report,
        )
        self.assertNotIn("учащиеся ученики", report)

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
        self.assertNotIn("Практическая работа:", report)
        self.assertNotIn("Обсуждение и участие:", report)
        self.assertNotIn("Положительным результатом", report)
        self.assertNotIn("Для дальнейшей работы", report)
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
            "Для дальнейшей работы рекомендуется повторить основные признаки либерализма, консерватизма и социализма.",
        ):
            self.assertIn(phrase, report)
        self.assertNotIn("Темы:", report)
        self.assertNotIn("Что делали на уроке:", report)

    def test_includes_tasks_and_participation(self):
        report = generate_feedback(
            class_name="11Н",
            topics="Политическое поведение",
            tasks="Сопоставляли политические идеологии и анализировали учебные ситуации",
            participation="Отвечали на вопросы и аргументировали свои позиции",
        )
        self.assertIn(
            "Практическая работа: Сопоставляли политические идеологии и анализировали учебные ситуации.",
            report,
        )
        self.assertIn(
            "Обсуждение и участие: Отвечали на вопросы и аргументировали свои позиции.",
            report,
        )

    def test_generates_target_length_when_teacher_provides_enough_detail(self):
        report = generate_feedback(
            class_name="11Н",
            topics="Политическое сознание; Политическое поведение",
            activities=(
                "Изучали уровни политического сознания, разбирали сущность "
                "политической идеологии, её основные виды и функции СМИ в политической жизни"
            ),
            tasks=(
                "Сопоставляли признаки либерализма, консерватизма и социализма, "
                "а также определяли, как идеологические установки связаны с политическим поведением"
            ),
            participation=(
                "Отвечали на вопросы по изученному материалу, формулировали определения "
                "и аргументировали различия между политическими знаниями и политическим сознанием"
            ),
            strengths=(
                "Ученики научились различать политические знания и политическое сознание "
                "и смогли объяснить роль идеологии в формировании политических взглядов"
            ),
            difficulties=(
                "При разграничении типов политической идеологии возникали затруднения, "
                "особенно при сравнении основных признаков либерализма, консерватизма и социализма"
            ),
            recommendations=(
                "Повторить основные признаки трёх рассмотренных идеологий и дополнительно "
                "отработать их распознавание в заданиях"
            ),
            additional_observations=(
                "При разборе примеров полезно обращать внимание на конкретные признаки, "
                "а не только на общее описание идеологии"
            ),
        )
        self.assertGreaterEqual(word_count(report), 150)
        self.assertLessEqual(word_count(report), 180)

    def test_includes_additional_observations(self):
        report = generate_feedback(
            class_name="9А",
            topics="Социальные группы",
            additional_observations="При обсуждении учащиеся приводили примеры социальных ролей",
        )
        self.assertIn(
            "Дополнительно можно отметить, что при обсуждении учащиеся приводили примеры социальных ролей.",
            report,
        )

    def test_does_not_add_duplicate_terminal_punctuation(self):
        report = generate_feedback(
            class_name="9А",
            topics="Социальные группы",
            activities="Выполнили задания.",
        )
        self.assertIn("В ходе занятия выполнили задания.", report)
        self.assertNotIn("задания..", report)

    def test_cleans_bulleted_lines(self):
        report = generate_feedback(
            class_name="9А",
            topics="- Социальные группы\n- Социальные нормы",
            active_students="- Несколько учеников\n- Группа 2",
        )
        self.assertIn(
            "темы «Социальные группы» и «Социальные нормы».",
            report,
        )
        self.assertIn("Активные участники занятия: Несколько учеников, Группа 2.", report)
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
        self.assertNotIn("активно участвовали", report)

    def test_normalises_whitespace(self):
        report = generate_feedback(
            class_name="  10П  ",
            topics="  Гражданское общество  ",
            activities="\nРазобрали   основные понятия.\n",
        )
        self.assertIn("В ходе занятия разобрали основные понятия.", report)
        self.assertIn("Класс: 10П", report)

    def test_preserves_initialisms(self):
        report = generate_feedback(
            class_name="11Н",
            topics="Политика",
            activities="СМИ выполняют важные функции в политической жизни",
        )
        self.assertIn("В ходе занятия СМИ выполняют важные функции", report)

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
