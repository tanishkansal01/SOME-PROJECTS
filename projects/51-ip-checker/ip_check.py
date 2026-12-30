"""Check whether an IPv4 address belongs to a given CIDR subnet."""

from __future__ import annotations

import argparse
import ipaddress


def ip_in_cidr(ip: str, cidr: str) -> bool:
    """Return True if IPv4 address `ip` is contained inside `cidr`."""
    addr = ipaddress.IPv4Address(ip.strip())
    net = ipaddress.IPv4Network(cidr.strip(), strict=False)
    return addr in net


def main() -> None:
    parser = argparse.ArgumentParser(description="Check if an IPv4 address is inside a CIDR block")
    parser.add_argument("ip", help="IPv4 address (e.g. 10.0.1.42)")
    parser.add_argument("cidr", help="CIDR range (e.g. 10.0.0.0/16)")
    args = parser.parse_args()

    try:
        inside = ip_in_cidr(args.ip, args.cidr)
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc

    verdict = "IS inside" if inside else "is NOT inside"
    print(f"{args.ip} {verdict} {args.cidr}.")


if __name__ == "__main__":
    main()
