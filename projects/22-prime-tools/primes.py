"""Prime number checker and Sieve of Eratosthenes generator."""

from __future__ import annotations

import argparse
import math


def is_prime(n: int) -> bool:
    """Return True if integer `n` is a prime number."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for divisor in range(3, math.isqrt(n) + 1, 2):
        if n % divisor == 0:
            return False
    return True


def primes_up_to(limit: int) -> list[int]:
    """Return all prime numbers <= `limit` using the Sieve of Eratosthenes."""
    if limit < 2:
        return []
    sieve = [True] * (limit + 1)
    sieve[0] = sieve[1] = False
    for p in range(2, math.isqrt(limit) + 1):
        if sieve[p]:
            for multiple in range(p * p, limit + 1, p):
                sieve[multiple] = False
    return [i for i, prime in enumerate(sieve) if prime]


def main() -> None:
    parser = argparse.ArgumentParser(description="Prime number utilities")
    sub = parser.add_subparsers(dest="command", required=True)

    check_p = sub.add_parser("check", help="Check whether a number is prime")
    check_p.add_argument("number", type=int)

    list_p = sub.add_parser("list", help="List all primes up to a limit")
    list_p.add_argument("limit", type=int)
    args = parser.parse_args()

    if args.command == "check":
        status = "is prime" if is_prime(args.number) else "is NOT prime"
        print(f"{args.number} {status}.")
    else:
        print(" ".join(str(p) for p in primes_up_to(args.limit)))


if __name__ == "__main__":
    main()
