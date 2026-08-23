"""Unit tests for catkey_ui.i18n"""
import unittest
from catkey_ui import i18n


class TestI18n(unittest.TestCase):
    def test_translation_fallback(self):
        i18n.set_language("en")
        self.assertEqual(i18n.current_language(), "en")
        self.assertEqual(i18n._("Apply"), "Apply")

    def test_switch_language(self):
        i18n.set_language("vi")
        self.assertEqual(i18n.current_language(), "vi")
        # Switch back to en
        i18n.set_language("en")
        self.assertEqual(i18n.current_language(), "en")

    def test_vietnamese_actually_translates(self):
        """Switching to VI must return translated strings, not English msgids.

        Regression: the .po catalog was never compiled to .mo, so gettext
        silently fell back to English and the language button did nothing.
        """
        i18n.set_language("vi")
        try:
            self.assertEqual(i18n._("Apply"), "Áp dụng")
            self.assertEqual(i18n._("General"), "Chung")
            # Unknown msgids fall back to the source string.
            self.assertEqual(i18n._("NoSuchMsgId"), "NoSuchMsgId")
        finally:
            i18n.set_language("en")
        # And English still returns the source msgid unchanged.
        self.assertEqual(i18n._("Apply"), "Apply")


if __name__ == "__main__":
    unittest.main()
