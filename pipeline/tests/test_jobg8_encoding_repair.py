import unittest

from scripts import service_admin_pipeline_core as core


class EncodingRepairTests(unittest.TestCase):
    def test_mixed_unicode_and_misencoded_punctuation(self):
        for char in ("–", "—", "‘", "’", "“", "”", "•", "…", "‑", "​", " ", "™"):
            for encoding in ("latin1", "cp1252"):
                try:
                    broken = char.encode("utf-8").decode(encoding)
                except UnicodeDecodeError:
                    continue
                with self.subTest(char=char, encoding=encoding):
                    # An emoji prevents whole-string CP1252/Latin-1 conversion.
                    original = "Café £27,000 🏢 " + broken + " office"
                    self.assertEqual(core.repair_utf8_punctuation_fragments(original),
                                     "Café £27,000 🏢 " + char + " office")
                    self.assertNotIn("â€", core.fix_encoding(original))

    def test_clean_unicode_is_unchanged(self):
        text = "Café £27,000 — office 🏢 français"
        self.assertEqual(core.fix_encoding(text), text)

    def test_incomplete_fragment_is_not_guessed(self):
        text = "Office 🏢 â€"
        self.assertEqual(core.repair_utf8_punctuation_fragments(text), text)
        self.assertIn("â€", core.fix_encoding(text))

    def test_clean_payload_preserves_salary_url_and_id(self):
        row = {"job_id": "123", "salary_min": 27000, "salary_max": 29000,
               "apply_url": "https://example.com/job?id=123",
               "description": "Office 🏢 â€‹ support"}
        result = core.clean_for_json(row)
        self.assertEqual(result["job_id"], row["job_id"])
        self.assertEqual(result["apply_url"], row["apply_url"])
        self.assertEqual(result["salary_min"], 27000)
        self.assertEqual(result["salary_max"], 29000)
        self.assertEqual(result["description"], "Office 🏢 \u200b support")


if __name__ == "__main__":
    unittest.main()
