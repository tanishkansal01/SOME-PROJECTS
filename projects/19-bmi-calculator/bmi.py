"""Body Mass Index (BMI) calculator with category classification."""

from __future__ import annotations

import argparse


def calculate_bmi(weight_kg: float, height_m: float) -> float:
    """Calculate BMI given weight in kilograms and height in meters."""
    if weight_kg <= 0 or height_m <= 0:
        raise ValueError("Weight and height must be positive numbers.")
    return round(weight_kg / (height_m ** 2), 2)


def classify_bmi(bmi: float) -> str:
    """Classify BMI value according to standard WHO thresholds."""
    if bmi < 18.5:
        return "Underweight"
    if bmi < 25.0:
        return "Normal weight"
    if bmi < 30.0:
        return "Overweight"
    return "Obese"


def main() -> None:
    parser = argparse.ArgumentParser(description="BMI Calculator")
    parser.add_argument("weight_kg", type=float, help="Weight in kilograms")
    parser.add_argument("height_cm", type=float, help="Height in centimeters")
    args = parser.parse_args()

    try:
        bmi = calculate_bmi(args.weight_kg, args.height_cm / 100.0)
        print(f"BMI: {bmi:.2f} ({classify_bmi(bmi)})")
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc


if __name__ == "__main__":
    main()
