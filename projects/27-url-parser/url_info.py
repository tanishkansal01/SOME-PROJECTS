"""Parse URL components and query parameters from the command line."""

from __future__ import annotations

import argparse
from urllib.parse import parse_qs, urlparse


def inspect_url(url: str) -> dict[str, object]:
    """Break a URL into its scheme, host, port, path, query dict, and fragment."""
    parsed = urlparse(url.strip())
    if not parsed.scheme or not parsed.netloc:
        raise ValueError("URL must include a scheme and host (e.g. https://example.com).")
    return {
        "scheme": parsed.scheme,
        "host": parsed.hostname or "",
        "port": parsed.port,
        "path": parsed.path or "/",
        "query": parse_qs(parsed.query),
        "fragment": parsed.fragment,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Inspect components of a URL")
    parser.add_argument("url", help="Full URL to parse")
    args = parser.parse_args()

    try:
        info = inspect_url(args.url)
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc

    for key in ("scheme", "host", "port", "path", "fragment"):
        print(f"{key:<10}: {info[key] if info[key] not in ('', None) else '-'}")
    print("query     :")
    query: dict[str, list[str]] = info["query"]  # type: ignore[assignment]
    if not query:
        print("  -")
    else:
        for param, values in query.items():
            print(f"  {param} = {', '.join(values)}")


if __name__ == "__main__":
    main()
