"""Look up standard HTTP status codes and descriptions."""

from __future__ import annotations

import argparse
from http import HTTPStatus


def describe_status(code: int) -> dict[str, str]:
    """Return phrase and description for a standard HTTP status code."""
    status = HTTPStatus(code)
    return {
        "code": str(status.value),
        "phrase": status.phrase,
        "description": status.description,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Look up an HTTP status code")
    parser.add_argument("code", type=int, help="Numeric HTTP status code (e.g. 404)")
    args = parser.parse_args()

    try:
        info = describe_status(args.code)
    except ValueError as exc:
        raise SystemExit(f"Unknown HTTP status code: {args.code}") from exc

    print(f"{info['code']} {info['phrase']}")
    print(info["description"])


if __name__ == "__main__":
    main()
