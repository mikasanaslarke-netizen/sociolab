import unittest

from sociolab.feedback import generate_feedback


class FeedbackGeneratorTests(unittest.TestCase):
    def test_combines_multiple_topics_into_one_report(self):
        report = generate_feedback(
            class_name="10П",
            topics="Гражданское общество\nПравовое государство",
        )
        self.assertIn("Гражданское общество, Правовое государство", report)
        self.assertEqual(report.count("Обратная связь"), 1)

    def test_omits_empty_optional_sections(self):
        report = generate_feedback(class_name="9А", topics="Социальные группы")
        self.assertNotIn("затруднения", report.lower())
        self.assertNotIn("активную работу", report.lower())

    def test_does_not_invent_student_names(self):
        report = generate_feedback(class_name="9А", topics="Социальные группы")
        self.assertNotIn("Иванов", report)
        self.assertNotIn("Петров", report)

    def test_includes_only_supplied_student_names(self):
        report = generate_feedback(
            class_name="9А",
            topics="Социальные группы",
            active_students="Анна\nМихаил",
        )
        self.assertIn("Анна, Михаил", report)

    def test_requires_class(self):
        with self.assertRaises(ValueError):
            generate_feedback(class_name="", topics="Социальные группы")

    def test_requires_at_least_one_topic(self):
        with self.assertRaises(ValueError):
            generate_feedback(class_name="9А", topics=" \n ")


if __name__ == "__main__":
    unittest.main()
