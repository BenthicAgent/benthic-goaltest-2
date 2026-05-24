import re
import subprocess
import sys
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

import utcnow


PROJECT_ROOT = Path(__file__).resolve().parents[1]
ISO_8601_UTC_SECONDS = re.compile(
    r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$"
)


class UtcNowTests(unittest.TestCase):
    def test_format_returns_iso_8601_utc_string(self) -> None:
        stamp = utcnow.format_utc_now()

        self.assertRegex(stamp, ISO_8601_UTC_SECONDS)
        parsed = datetime.fromisoformat(stamp.replace("Z", "+00:00"))
        self.assertEqual(parsed.tzinfo, timezone.utc)

    def test_format_converts_aware_datetime_to_utc(self) -> None:
        source_zone = timezone(timedelta(hours=2))
        source = datetime(2026, 5, 24, 12, 34, 56, tzinfo=source_zone)

        self.assertEqual(utcnow.format_utc_now(source), "2026-05-24T10:34:56Z")

    def test_format_rejects_non_datetime_input(self) -> None:
        with self.assertRaises(TypeError):
            utcnow.format_utc_now("2026-05-24T10:34:56Z")  # type: ignore[arg-type]

    def test_format_rejects_naive_datetime(self) -> None:
        with self.assertRaises(ValueError):
            utcnow.format_utc_now(datetime(2026, 5, 24, 10, 34, 56))

    def test_module_entry_point_prints_timestamp(self) -> None:
        result = subprocess.run(
            [sys.executable, "-m", "utcnow"],
            check=False,
            text=True,
            capture_output=True,
        )

        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stderr, "")
        self.assertRegex(result.stdout.strip(), ISO_8601_UTC_SECONDS)

    def test_executable_wrapper_prints_timestamp(self) -> None:
        result = subprocess.run(
            [str(PROJECT_ROOT / "utcnow")],
            check=False,
            text=True,
            capture_output=True,
        )

        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stderr, "")
        self.assertRegex(result.stdout.strip(), ISO_8601_UTC_SECONDS)

    def test_module_entry_point_rejects_unexpected_arguments(self) -> None:
        result = subprocess.run(
            [sys.executable, "-m", "utcnow", "unexpected"],
            check=False,
            text=True,
            capture_output=True,
        )

        self.assertEqual(result.returncode, 2)
        self.assertIn("usage:", result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        self.assertEqual(result.stdout, "")


if __name__ == "__main__":
    unittest.main()
