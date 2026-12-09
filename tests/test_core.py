import unittest

from hello_world.core import greet


class GreetTests(unittest.TestCase):
    def test_default_greeting(self) -> None:
        self.assertEqual(greet(), "Hello, World!")

    def test_named_greeting(self) -> None:
        self.assertEqual(greet("Legnar"), "Hello, Legnar!")

    def test_surrounding_spaces_are_trimmed(self) -> None:
        self.assertEqual(greet("  Ana  "), "Hello, Ana!")

    def test_blank_name_falls_back_to_default(self) -> None:
        self.assertEqual(greet("   "), "Hello, World!")


if __name__ == "__main__":
    unittest.main()
