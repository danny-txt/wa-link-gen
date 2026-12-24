import unittest

from wa_link_gen.core import links_from_csv, normalize_phone, wa_link


class NormalizeTest(unittest.TestCase):
    def test_indonesian_formats(self):
        self.assertEqual(normalize_phone("0812-3456-7890"), "6281234567890")
        self.assertEqual(normalize_phone("+62 812 3456 7890"), "6281234567890")
        self.assertEqual(normalize_phone("6281234567890"), "6281234567890")
        self.assertEqual(normalize_phone("81234567890"), "6281234567890")

    def test_invalid(self):
        with self.assertRaises(ValueError):
            normalize_phone("123")


class LinkTest(unittest.TestCase):
    def test_plain_and_message(self):
        self.assertEqual(wa_link("081234567890"), "https://wa.me/6281234567890")
        self.assertEqual(
            wa_link("081234567890", "Halo, mau order!"),
            "https://wa.me/6281234567890?text=Halo%2C%20mau%20order%21",
        )

    def test_csv_batch_with_bad_row(self):
        rows = links_from_csv(
            "name,phone\nBudi,081234567890\nRusak,123\n",
            "Halo {name}",
        )
        self.assertIn("wa.me/6281234567890", rows[0]["link"])
        self.assertIn("Halo%20Budi", rows[0]["link"])
        self.assertIn("error", rows[1])

    def test_csv_requires_phone_column(self):
        with self.assertRaises(ValueError):
            links_from_csv("name\nBudi\n")


if __name__ == "__main__":
    unittest.main()
