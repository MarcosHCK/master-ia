#!/usr/bin/env python3
"""Generate a Mamdani FIS for an MF58 thermistor voltage divider.

The generated system maps divider voltage to temperature using N calibration
samples uniformly spaced from -20 to 100 degrees Celsius. The divider is
assumed to be wired as +5 V -> thermistor -> Vout -> 10 kOhm -> GND.
"""

import argparse
import math
from pathlib import Path


TEMPERATURE_MIN_C = -20.0
TEMPERATURE_MAX_C = 100.0
REFERENCE_TEMPERATURE_K = 25.0 + 273.15
SUPPLY_V = 5.0
FIXED_RESISTOR_OHM = 10_000.0
DEFAULT_OUTPUT = Path(__file__).resolve().with_name("fuzzy.fis")


def positive_finite_float(value: str) -> float:
    """Parse a positive finite number for the thermistor parameters."""
    try:
        number = float(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("must be a positive finite number") from exc
    if not math.isfinite(number) or number <= 0:
        raise argparse.ArgumentTypeError("must be a positive finite number")
    return number


def rule_count(value: str) -> int:
    """Parse the number of sample points/rules (at least two are needed)."""
    try:
        number = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("must be an integer of at least 2") from exc
    if number < 2:
        raise argparse.ArgumentTypeError("must be an integer of at least 2")
    return number


def format_number(value: float) -> str:
    """Format a floating-point value compactly for a FIS text file."""
    return f"{value:.12g}"


def calibration_samples(r25_ohm: float, b_kelvin: float, count: int):
    """Return (temperatures_C, voltages_V) for the requested uniform grid."""
    temperatures = [
        TEMPERATURE_MIN_C
        + i * (TEMPERATURE_MAX_C - TEMPERATURE_MIN_C) / (count - 1)
        for i in range(count)
    ]
    voltages = []

    for temperature_c in temperatures:
        temperature_k = temperature_c + 273.15
        resistance = r25_ohm * math.exp(
            b_kelvin * (1.0 / temperature_k - 1.0 / REFERENCE_TEMPERATURE_K)
        )
        voltage = SUPPLY_V * FIXED_RESISTOR_OHM / (resistance + FIXED_RESISTOR_OHM)
        if not math.isfinite(voltage):
            raise ValueError("Thermistor parameters produced a non-finite divider voltage")
        voltages.append(voltage)

    if any(right <= left for left, right in zip(voltages, voltages[1:])):
        raise ValueError(
            "Thermistor parameters do not produce distinct increasing voltages "
            "over -20 to 100 C; check R25 and B"
        )

    return temperatures, voltages


def membership_functions(values: list[float], prefix: str) -> list[str]:
    """Build overlapping triangular sets with trapezoidal end shoulders."""
    count = len(values)
    lines = []

    for index, center in enumerate(values):
        name = f"{prefix}{index + 1}"

        if count == 2:
            gap = values[1] - values[0]
            if index == 0:
                kind = "trimf"
                parameters = (center - gap, center, values[1])
            else:
                kind = "trimf"
                parameters = (values[0], center, center + gap)
        elif index == 0:
            gap = values[1] - values[0]
            kind = "trapmf"
            parameters = (center - gap, center, center + gap / 2, values[1])
        elif index == count - 1:
            gap = values[-1] - values[-2]
            kind = "trapmf"
            parameters = (values[-2], center - gap / 2, center, center + gap)
        else:
            kind = "trimf"
            parameters = (values[index - 1], center, values[index + 1])

        formatted = " ".join(format_number(value) for value in parameters)
        lines.append(f"MF{index + 1}='{name}':'{kind}',[{formatted}]")

    return lines


def make_fis(r25_ohm: float, b_kelvin: float, count: int) -> str:
    """Create the FIS text for the thermistor voltage-to-temperature mapping."""
    temperatures, voltages = calibration_samples(r25_ohm, b_kelvin, count)
    voltage_range = f"[{format_number(voltages[0])} {format_number(voltages[-1])}]"
    temperature_range = (
        f"[{format_number(TEMPERATURE_MIN_C)} {format_number(TEMPERATURE_MAX_C)}]"
    )

    lines = [
        "% MF58 beta-model calibration; temperatures are in degrees Celsius.",
        f"% R25={format_number(r25_ohm)} ohm, B={format_number(b_kelvin)} K.",
        "% Divider: +5 V -> MF58 -> Vout -> 10 kOhm -> GND.",
        "[System]",
        "Name='MF58TemperatureEstimator'",
        "Type='mamdani'",
        "Version=2.0",
        "NumInputs=1",
        "NumOutputs=1",
        f"NumRules={count}",
        "AndMethod='min'",
        "OrMethod='max'",
        "ImpMethod='min'",
        "AggMethod='max'",
        "DefuzzMethod='centroid'",
        "",
        "[Input1]",
        "Name='Voltage'",
        f"Range={voltage_range}",
        f"NumMFs={count}",
        *membership_functions(voltages, "V"),
        "",
        "[Output1]",
        "Name='Temperature'",
        f"Range={temperature_range}",
        f"NumMFs={count}",
        *membership_functions(temperatures, "T"),
        "",
        "[Rules]",
    ]
    lines.extend(f"{i} , {i} (1) : 1" for i in range(1, count + 1))
    return "\n".join(lines) + "\n"


def generate_fis(
    r25_ohm: float, b_kelvin: float, count: int, output_path: Path
) -> Path:
    """Generate the FIS file and return its path."""
    output_path = Path(output_path)
    if output_path.suffix.lower() != ".fis":
        raise ValueError("The output file must have a .fis extension")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(make_fis(r25_ohm, b_kelvin, count), encoding="utf-8")
    return output_path


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description=(
            "Generate a one-input/one-output Mamdani FIS mapping MF58 divider "
            "voltage to temperature over -20 to 100 C."
        )
    )
    parser.add_argument("R25", type=positive_finite_float, help="thermistor resistance at 25 C, in ohms")
    parser.add_argument("B", type=positive_finite_float, help="thermistor beta value, in kelvin")
    parser.add_argument("N", type=rule_count, help="number of uniformly spaced samples and rules (>= 2)")
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help=f"output .fis path (default: {DEFAULT_OUTPUT})",
    )
    args = parser.parse_args()

    try:
        output_path = generate_fis(args.R25, args.B, args.N, args.output)
    except (OSError, OverflowError, ValueError) as exc:
        parser.error(str(exc))

    print(f"Wrote {output_path.resolve()}")
