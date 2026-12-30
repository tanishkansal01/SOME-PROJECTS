"""CLI unit converter for length, weight, and temperature."""

from __future__ import annotations

import argparse

LENGTH_TO_METERS: dict[str, float] = {
    "mm": 0.001,
    "cm": 0.01,
    "m": 1.0,
    "km": 1000.0,
    "in": 0.0254,
    "ft": 0.3048,
    "yd": 0.9144,
    "mi": 1609.344,
}

WEIGHT_TO_KG: dict[str, float] = {
    "mg": 0.000001,
    "g": 0.001,
    "kg": 1.0,
    "lb": 0.45359237,
    "oz": 0.028349523125,
}


def convert_temperature(value: float, src: str, dst: str) -> float:
    """Convert temperature between Celsius (c), Fahrenheit (f), and Kelvin (k)."""
    src, dst = src.lower(), dst.lower()
    if src == dst:
        return value
    # Convert to Celsius first
    if src == "c":
        celsius = value
    elif src == "f":
        celsius = (value - 32.0) * 5.0 / 9.0
    elif src == "k":
        celsius = value - 273.15
    else:
        raise ValueError(f"Unsupported temperature unit '{src}'. Use c, f, or k.")

    if dst == "c":
        return celsius
    if dst == "f":
        return celsius * 9.0 / 5.0 + 32.0
    if dst == "k":
        return celsius + 273.15
    raise ValueError(f"Unsupported temperature unit '{dst}'. Use c, f, or k.")


def convert(value: float, src: str, dst: str) -> float:
    """Convert a value between compatible units."""
    s, d = src.lower(), dst.lower()
    if s in LENGTH_TO_METERS and d in LENGTH_TO_METERS:
        return value * LENGTH_TO_METERS[s] / LENGTH_TO_METERS[d]
    if s in WEIGHT_TO_KG and d in WEIGHT_TO_KG:
        return value * WEIGHT_TO_KG[s] / WEIGHT_TO_KG[d]
    if s in {"c", "f", "k"} and d in {"c", "f", "k"}:
        return convert_temperature(value, s, d)
    raise ValueError(f"Cannot convert from '{src}' to '{dst}'.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Unit Converter (length, weight, temperature)")
    parser.add_argument("value", type=float, help="Numeric value to convert")
    parser.add_argument("src", help="Source unit (e.g. km, mi, kg, lb, c, f, k)")
    parser.add_argument("dst", help="Target unit")
    args = parser.parse_args()

    try:
        result = convert(args.value, args.src, args.dst)
        print(f"{args.value:g} {args.src} = {result:.4g} {args.dst}")
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc


if __name__ == "__main__":
    main()
