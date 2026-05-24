# utcnow

Tiny standard-library-only Python CLI that prints the current UTC time in
ISO-8601 format.

## Usage

```sh
./utcnow
```

or:

```sh
python3 -m utcnow
```

Example output:

```text
2026-05-24T23:31:00Z
```

## Test

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests
```
