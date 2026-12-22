import unittest

from Tanqeeh import Tanqeeh


class TanqeehTests(unittest.TestCase):
    def setUp(self):
        self.cleaner = Tanqeeh()

    def test_remove_tatweel(self):
        self.assertEqual(self.cleaner.remove_tatweel("الســـلام"), "السلام")

    def test_unify_alef_and_final_ya(self):
        self.assertEqual(self.cleaner.unify_alef("أإآٱ"), "اااا")
        self.assertEqual(self.cleaner.unify_final_ya("موسى"), "موسي")

    def test_remove_numbers_all_digit_sets(self):
        # Western, Arabic-Indic, and Eastern Arabic-Indic digits.
        self.assertEqual(self.cleaner.remove_numbers("عام 2026 و١٤٤٧ و۲۰۲۶"), "عام  و و")

    def test_replace_numbers_with_words_arabic_indic(self):
        self.assertEqual(
            self.cleaner.replace_numbers_with_words("العدد ١٢٣"),
            "العدد واحد اثنان ثلاثة",
        )
        self.assertEqual(
            self.cleaner.replace_numbers_with_words("123"),
            "واحد اثنان ثلاثة",
        )

    def test_remove_repeated_chars_and_words(self):
        self.assertEqual(self.cleaner.remove_repeated_chars("مررررحبا"), "مرحبا")
        self.assertEqual(self.cleaner.remove_repeated_words("سلام سلام عليكم"), "سلام عليكم")

    def test_full_clean_smoke(self):
        cleaned = self.cleaner.full_clean("مررررحبااا 🌟 هذا نص تجريبي ١٢٣ !!!")
        self.assertNotIn("🌟", cleaned)
        self.assertNotIn("١", cleaned)
        self.assertIn("مرحبا", cleaned)


if __name__ == "__main__":
    unittest.main()
