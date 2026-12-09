import io
import unittest
from contextlib import redirect_stdout

from hello_world.cli import main


class CliTests(unittest.TestCase):
    def run_main(self, argv: list[str]) -> tuple[int, str]:
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            code = main(argv)
        return code, buffer.getvalue()

    def test_default_output(self) -> None:
        code, output = self.run_main([])
        self.assertEqual(code, 0)
        self.assertEqual(output, "Hello, World!\n")

    def test_name_option(self) -> None:
        code, output = self.run_main(["--name", "Legnar"])
        self.assertEqual(code, 0)
        self.assertEqual(output, "Hello, Legnar!\n")

    def test_blank_name_falls_back_to_default(self) -> None:
        code, output = self.run_main(["--name", "  "])
        self.assertEqual(code, 0)
        self.assertEqual(output, "Hello, World!\n")

    def test_unknown_option_exits_with_error(self) -> None:
        with redirect_stdout(io.StringIO()):
            with self.assertRaises(SystemExit) as raised:
                main(["--nope"])
        self.assertEqual(raised.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
