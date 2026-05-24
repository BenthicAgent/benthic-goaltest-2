"""Tiny command line utility for printing the current UTC timestamp."""

from __future__ import annotations

import argparse
from collections.abc import Sequence
from datetime import datetime, timezone


def format_utc_now(moment: datetime | None = None) -> str:
    """Return an ISO-8601 UTC timestamp with a trailing ``Z`` designator.

    When ``moment`` is omitted, the current UTC time is read from the system
    clock. Tests can pass a timezone-aware ``datetime`` so the formatting path
    can be verified deterministically without mocking global time functions.
    """

    # The production path creates an aware UTC datetime so the output never
    # depends on the host machine's local timezone setting.
    if moment is None:
        moment = datetime.now(timezone.utc)

    # The optional argument is validated because callers may pass fixed values
    # in tests or library usage; explicit errors are easier to diagnose than
    # attribute errors from datetime operations below.
    if not isinstance(moment, datetime):
        raise TypeError("moment must be a datetime instance or None")

    # Naive datetimes do not identify the timezone they represent, so accepting
    # them would make the UTC contract ambiguous.
    if moment.tzinfo is None or moment.utcoffset() is None:
        raise ValueError("moment must be timezone-aware")

    # Convert any aware datetime to UTC, omit microseconds for stable CLI-sized
    # output, and use the common ISO-8601 UTC suffix instead of "+00:00".
    return moment.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def _build_parser() -> argparse.ArgumentParser:
    """Create the CLI parser that rejects unsupported external inputs."""

    return argparse.ArgumentParser(
        prog="utcnow",
        description="Print the current UTC time in ISO-8601 format.",
    )


def main(argv: Sequence[str] | None = None) -> int:
    """Run the CLI and return a process exit code."""

    parser = _build_parser()
    parser.parse_args(argv)
    print(format_utc_now())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
