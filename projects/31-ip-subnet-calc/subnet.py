"""IPv4 subnet information calculator using Python's ipaddress module."""

from __future__ import annotations

import argparse
import ipaddress


def subnet_info(cidr: str) -> dict[str, object]:
    """Compute network, broadcast, mask, and host count for an IPv4 CIDR block."""
    network = ipaddress.IPv4Network(cidr.strip(), strict=False)
    total_addresses = network.num_addresses
    usable_hosts = max(0, total_addresses - 2) if network.prefixlen < 31 else total_addresses
    hosts = list(network.hosts()) if network.prefixlen < 31 else list(network)
    first_host = str(hosts[0]) if hosts else None
    last_host = str(hosts[-1]) if hosts else None

    return {
        "network": str(network.network_address),
        "netmask": str(network.netmask),
        "broadcast": str(network.broadcast_address),
        "prefix": network.prefixlen,
        "total_addresses": total_addresses,
        "usable_hosts": usable_hosts,
        "first_host": first_host,
        "last_host": last_host,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Inspect an IPv4 CIDR subnet")
    parser.add_argument("cidr", help="CIDR notation (e.g. 192.168.1.0/24)")
    args = parser.parse_args()

    try:
        info = subnet_info(args.cidr)
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc

    for key, val in info.items():
        print(f"{key:<16}: {val}")


if __name__ == "__main__":
    main()
