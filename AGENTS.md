# Project State Notes

## CLI State Machine

- No arguments: print one UTC ISO-8601 timestamp to stdout and exit 0.
- Unsupported arguments: let argparse print usage to stderr and exit 2.
- Formatting helper input is optional; omitted input reads the current UTC clock.
- Formatting helper rejects non-datetime values and naive datetimes with explicit exceptions.
