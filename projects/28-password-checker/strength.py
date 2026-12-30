"""Password strength auditor with actionable feedback."""

from __future__ import annotations

import argparse
import re

COMMON_PASSWORDS: frozenset[str] = frozenset({
    "password", "123456", "12345678", "qwerty", "admin", "letmein", "welcome",
})


def audit_password(password: str) -> dict[str, object]:
    """Evaluate password strength on a 0-5 scale with improvement tips."""
    tips: list[str] = []
    score = 0

    if password.lower() in COMMON_PASSWORDS:
        return {"score": 0, "rating": "Very Weak", "tips": ["Avoid commonly used passwords."]}

    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
        tips.append("Use at least 12 characters for stronger security.")
    else:
        tips.append("Increase length to at least 8-12 characters.")

    if re.search(r"[a-z]", password) and re.search(r"[A-Z]", password):
        score += 1
    else:
        tips.append("Mix uppercase and lowercase letters.")

    if re.search(r"\d", password):
        score += 1
    else:
        tips.append("Add at least one digit.")

    if re.search(r"[^A-Za-z0-9]", password):
        score += 1
    else:
        tips.append("Include a special symbol (e.g. ! @ # $).")

    if score >= 5:
        rating = "Strong"
    elif score >= 3:
        rating = "Medium"
    else:
        rating = "Weak"

    return {"score": score, "rating": rating, "tips": tips}


def main() -> None:
    parser = argparse.ArgumentParser(description="Audit password strength")
    parser.add_argument("password", help="Password to evaluate")
    args = parser.parse_args()

    result = audit_password(args.password)
    print(f"Rating: {result['rating']} ({result['score']}/5)")
    for tip in result["tips"]:
        print(f"  - {tip}")


if __name__ == "__main__":
    main()
