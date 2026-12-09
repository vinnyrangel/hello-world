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

    def test_default_output_has_vinicius_date_and_city(self) -> None:
        code, output = self.run_main(["--date", "2026-12-07"])
        self.assertEqual(code, 0)
        self.assertEqual(
            output,
            "Hello, Vinicius! Today is 2026-12-07.\nLocation: Joinville/SC.\n",
        )

    def test_name_option(self) -> None:
        code, output = self.run_main(
            ["--name", "Legnar", "--date", "2026-12-07"]
        )
        self.assertEqual(code, 0)
        self.assertEqual(
            output,
            "Hello, Legnar! Today is 2026-12-07.\nLocation: Joinville/SC.\n",
        )

    def test_blank_name_falls_back_to_default(self) -> None:
        code, output = self.run_main(["--name", "  ", "--date", "2026-12-07"])
        self.assertEqual(code, 0)
        self.assertEqual(
            output,
            "Hello, World! Today is 2026-12-07.\nLocation: Joinville/SC.\n",
        )

    def test_city_option(self) -> None:
        code, output = self.run_main(
            ["--city", "Florianópolis/SC", "--date", "2026-12-07"]
        )
        self.assertEqual(code, 0)
        self.assertEqual(
            output,
            "Hello, Vinicius! Today is 2026-12-07.\n"
            "Location: Florianópolis/SC.\n",
        )

    def test_blank_city_falls_back_to_default(self) -> None:
        code, output = self.run_main(["--city", "  ", "--date", "2026-12-07"])
        self.assertEqual(code, 0)
        self.assertEqual(
            output,
            "Hello, Vinicius! Today is 2026-12-07.\nLocation: Joinville/SC.\n",
        )

    def test_invalid_date_exits_with_error(self) -> None:
        with redirect_stdout(io.StringIO()):
            with self.assertRaises(SystemExit) as raised:
                main(["--date", "07/12/2026"])
        self.assertEqual(raised.exception.code, 2)

    def test_unknown_option_exits_with_error(self) -> None:
        with redirect_stdout(io.StringIO()):
            with self.assertRaises(SystemExit) as raised:
                main(["--nope"])
        self.assertEqual(raised.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
