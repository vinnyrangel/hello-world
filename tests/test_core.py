import unittest
from datetime import date

from hello_world.core import greet

FIXED_DAY = date(2026, 12, 7)


class GreetTests(unittest.TestCase):
    def test_default_greeting_with_fixed_date(self) -> None:
        self.assertEqual(greet(today=FIXED_DAY), "Hello, World! Today is 2026-12-07.")

    def test_named_greeting(self) -> None:
        self.assertEqual(
            greet("Legnar", today=FIXED_DAY),
            "Hello, Legnar! Today is 2026-12-07.",
        )

    def test_surrounding_spaces_are_trimmed(self) -> None:
        self.assertEqual(
            greet("  Ana  ", today=FIXED_DAY),
            "Hello, Ana! Today is 2026-12-07.",
        )

    def test_blank_name_falls_back_to_default(self) -> None:
        self.assertEqual(
            greet("   ", today=FIXED_DAY),
            "Hello, World! Today is 2026-12-07.",
        )

    def test_uses_current_date_when_none_given(self) -> None:
        self.assertIn(f"Today is {date.today().isoformat()}.", greet("Vinicius"))


if __name__ == "__main__":
    unittest.main()
