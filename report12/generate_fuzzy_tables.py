#!/usr/bin/env python3
"""Generate the fixed-point C tables used by fuzzy.c from system.fis."""

from __future__ import annotations

import argparse
import math
import re
import sys
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path


SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_FIS = SCRIPT_DIR / "system.fis"
DEFAULT_OUTPUT = SCRIPT_DIR / "fuzzytables.h"
FIXED_POINT_SCALE = Decimal(100)
OUTPUT_PERCENT_SCALE = Decimal(100)
INT16_MIN = -(2**15)
INT16_MAX = 2**15 - 1
MAX_INPUTS = 4
MAX_OUTPUTS = 4
MAX_INPUT_MFS = 4
MAX_OUTPUT_MFS = 3

SECTION_RE = re.compile(r"(?m)^\[([^\]\r\n]+)]\s*$")
PROPERTY_RE = re.compile(r"^\s*([A-Za-z][A-Za-z0-9_]*)\s*=\s*(.*?)\s*$")
MF_RE = re.compile(
    r"^\s*MF(?P<index>\d+)\s*=\s*'(?P<label>[^']+)'\s*:\s*"
    r"'(?P<kind>[^']+)'\s*,\s*\[(?P<params>[^]]+)\]\s*$",
    re.IGNORECASE,
)
RULE_RE = re.compile(
    r"^\s*(?P<antecedent>.*?)\s*,\s*(?P<consequent>.*?)\s*"
    r"\(\s*(?P<weight>[^)]+)\s*\)\s*:\s*(?P<connection>\d+)\s*$"
)
RANGE_RE = re.compile(r"^\[\s*([^\s]+)\s+([^\s]+)\s*]$")


@dataclass(frozen=True)
class Membership:
    label: str
    kind: str
    parameters: tuple[Decimal, ...]


@dataclass(frozen=True)
class Variable:
    name: str
    lower: Decimal
    upper: Decimal
    memberships: tuple[Membership, ...]


@dataclass(frozen=True)
class Rule:
    antecedent: tuple[int, ...]
    consequent: tuple[int, ...]


@dataclass(frozen=True)
class FIS:
    name: str
    inputs: tuple[Variable, ...]
    outputs: tuple[Variable, ...]
    rules: tuple[Rule, ...]


def decimal_number(text: str, description: str) -> Decimal:
    try:
        value = Decimal(text.strip())
    except InvalidOperation as exc:
        raise ValueError(f"invalid {description}: {text!r}") from exc
    if not value.is_finite():
        raise ValueError(f"{description} must be finite: {text!r}")
    return value


def parse_sections(text: str) -> list[tuple[str, list[str]]]:
    matches = list(SECTION_RE.finditer(text))
    if not matches:
        raise ValueError("FIS file contains no sections")

    sections: list[tuple[str, list[str]]] = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        body = text[match.end() : end]
        sections.append((match.group(1).strip(), body.splitlines()))
    return sections


def parse_properties(lines: list[str]) -> tuple[dict[str, str], list[Membership]]:
    properties: dict[str, str] = {}
    membership_rows: list[tuple[int, Membership]] = []

    for line in lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("%", ";")):
            continue

        mf_match = MF_RE.match(line)
        if mf_match:
            index = int(mf_match.group("index"))
            kind = mf_match.group("kind").lower()
            tokens = mf_match.group("params").split()
            parameters = tuple(
                decimal_number(token, f"MF{index} parameter") for token in tokens
            )
            expected_count = {"trimf": 3, "trapmf": 4}.get(kind)
            if expected_count is None:
                raise ValueError(f"unsupported membership function type {kind!r}")
            if len(parameters) != expected_count:
                raise ValueError(
                    f"MF{index} ({kind}) requires {expected_count} parameters"
                )
            if any(left > right for left, right in zip(parameters, parameters[1:])):
                raise ValueError(f"MF{index} parameters must be nondecreasing")
            membership_rows.append(
                (
                    index,
                    Membership(mf_match.group("label"), kind, parameters),
                )
            )
            continue

        property_match = PROPERTY_RE.match(line)
        if property_match:
            key, value = property_match.groups()
            properties[key.casefold()] = value

    membership_rows.sort(key=lambda item: item[0])
    indices = [index for index, _ in membership_rows]
    if indices != list(range(1, len(indices) + 1)):
        raise ValueError("membership function indices must be sequential from MF1")
    memberships = [membership for _, membership in membership_rows]
    if len({membership.label.casefold() for membership in memberships}) != len(
        memberships
    ):
        raise ValueError("membership labels must be unique within each variable")
    return properties, memberships


def parse_variable(section_name: str, lines: list[str]) -> Variable:
    properties, memberships = parse_properties(lines)
    name = unquote(properties.get("name", ""))
    if not name:
        raise ValueError(f"[{section_name}] is missing Name")
    if "range" not in properties:
        raise ValueError(f"[{section_name}] is missing Range")
    range_match = RANGE_RE.match(properties["range"])
    if not range_match:
        raise ValueError(f"[{section_name}] has invalid Range {properties['range']!r}")
    lower = decimal_number(range_match.group(1), f"{name} lower range")
    upper = decimal_number(range_match.group(2), f"{name} upper range")
    if lower >= upper:
        raise ValueError(f"{name} range must be increasing")
    if not memberships:
        raise ValueError(f"[{section_name}] has no membership functions")
    declared_count = int(properties.get("nummfs", "-1"))
    if declared_count != len(memberships):
        raise ValueError(
            f"[{section_name}] NumMFs={declared_count}, but parsed {len(memberships)}"
        )
    return Variable(name, lower, upper, tuple(memberships))


def unquote(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == "'" and value[-1] == "'":
        return value[1:-1]
    return value


def parse_index_vector(text: str, expected_count: int, description: str) -> tuple[int, ...]:
    try:
        values = tuple(int(token) for token in text.split())
    except ValueError as exc:
        raise ValueError(f"invalid {description} indices {text!r}") from exc
    if len(values) != expected_count:
        raise ValueError(
            f"{description} has {len(values)} indices; expected {expected_count}"
        )
    if any(value < 0 or value > 255 for value in values):
        raise ValueError(f"{description} indices must be in the range 0..255")
    return values


def parse_fis(text: str) -> FIS:
    sections = parse_sections(text)
    section_map: dict[str, list[str]] = {}
    for name, lines in sections:
        key = name.casefold()
        if key in section_map:
            raise ValueError(f"duplicate FIS section [{name}]")
        section_map[key] = lines

    if "system" not in section_map or "rules" not in section_map:
        raise ValueError("FIS must contain [System] and [Rules] sections")

    system_properties, _ = parse_properties(section_map["system"])
    fis_name = unquote(system_properties.get("name", "system"))
    required_methods = {
        "type": "mamdani",
        "andmethod": "min",
        "ormethod": "max",
        "impmethod": "min",
        "aggmethod": "max",
        "defuzzmethod": "centroid",
    }
    for key, expected in required_methods.items():
        actual = unquote(system_properties.get(key, "")).casefold()
        if actual != expected:
            raise ValueError(
                f"unsupported {key}: expected {expected!r}, found {actual or '(missing)'!r}"
            )

    def section_index(item: tuple[str, list[str]]) -> int:
        return int(re.search(r"\d+", item[0]).group())

    input_sections = sorted(
        (
            (name, lines)
            for name, lines in sections
            if re.fullmatch(r"input\d+", name, re.IGNORECASE)
        ),
        key=section_index,
    )
    output_sections = sorted(
        (
            (name, lines)
            for name, lines in sections
            if re.fullmatch(r"output\d+", name, re.IGNORECASE)
        ),
        key=section_index,
    )
    inputs = tuple(parse_variable(name, lines) for name, lines in input_sections)
    outputs = tuple(parse_variable(name, lines) for name, lines in output_sections)

    if len(inputs) != int(system_properties.get("numinputs", "-1")):
        raise ValueError("NumInputs does not match the Input sections")
    if len(outputs) != int(system_properties.get("numoutputs", "-1")):
        raise ValueError("NumOutputs does not match the Output sections")
    if len(inputs) != MAX_INPUTS or len(outputs) != MAX_OUTPUTS:
        raise ValueError(
            f"this evaluator requires exactly {MAX_INPUTS} inputs and "
            f"{MAX_OUTPUTS} outputs"
        )
    for variable in inputs:
        if len(variable.memberships) > MAX_INPUT_MFS:
            raise ValueError(
                f"{variable.name} has {len(variable.memberships)} MFs; "
                f"capacity is {MAX_INPUT_MFS}"
            )
    for variable in outputs:
        if len(variable.memberships) > MAX_OUTPUT_MFS:
            raise ValueError(
                f"{variable.name} has {len(variable.memberships)} MFs; "
                f"capacity is {MAX_OUTPUT_MFS}"
            )

    rules: list[Rule] = []
    for line_number, line in enumerate(section_map["rules"], 1):
        stripped = line.strip()
        if not stripped or stripped.startswith(("%", ";")):
            continue
        match = RULE_RE.match(line)
        if not match:
            raise ValueError(f"invalid rule syntax on [Rules] line {line_number}")
        weight = decimal_number(match.group("weight"), "rule weight")
        connection = int(match.group("connection"))
        if weight != 1:
            raise ValueError("only rule weights of 1 are supported")
        if connection != 1:
            raise ValueError("only AND-connected rules (connection 1) are supported")

        antecedent = parse_index_vector(
            match.group("antecedent"), len(inputs), "antecedent"
        )
        consequent = parse_index_vector(
            match.group("consequent"), len(outputs), "consequent"
        )
        for index, (value, variable) in enumerate(zip(antecedent, inputs), 1):
            if value > len(variable.memberships):
                raise ValueError(
                    f"rule {len(rules) + 1}: input {index} MF index {value} "
                    f"is invalid for {variable.name}"
                )
        for index, (value, variable) in enumerate(zip(consequent, outputs), 1):
            if value > len(variable.memberships):
                raise ValueError(
                    f"rule {len(rules) + 1}: output {index} MF index {value} "
                    f"is invalid for {variable.name}"
                )
        rules.append(Rule(antecedent, consequent))

    expected_rules = int(system_properties.get("numrules", "-1"))
    if len(rules) != expected_rules:
        raise ValueError(f"NumRules={expected_rules}, but parsed {len(rules)} rules")
    if not rules:
        raise ValueError("FIS contains no rules")
    if len(rules) > 255:
        raise ValueError("this evaluator supports at most 255 rules")

    return FIS(fis_name, inputs, outputs, tuple(rules))


def to_fixed(value: Decimal, description: str) -> int:
    scaled = int((value * FIXED_POINT_SCALE).to_integral_value(rounding=ROUND_HALF_UP))
    if not INT16_MIN <= scaled <= INT16_MAX:
        raise ValueError(f"{description}={value} exceeds the int16 fixed-point range")
    return scaled


def output_to_percent(value: Decimal, variable: Variable, description: str) -> int:
    normalized = (value - variable.lower) * OUTPUT_PERCENT_SCALE / (
        variable.upper - variable.lower
    )
    scaled = int(normalized.to_integral_value(rounding=ROUND_HALF_UP))
    if not INT16_MIN <= scaled <= INT16_MAX:
        raise ValueError(f"{description} exceeds the int16 normalized output range")
    return scaled


def c_identifier(text: str) -> str:
    return re.sub(r"[^A-Za-z0-9_]+", "_", text).strip("_") or "variable"


def c_mf(membership: Membership, output: bool, variable: Variable) -> str:
    if membership.kind == "trimf":
        values = list(membership.parameters) + [membership.parameters[-1]]
        kind = "FUZZY_TRIANGLE"
    else:
        values = list(membership.parameters)
        kind = "FUZZY_TRAPEZOID"

    if output:
        quantized = [
            output_to_percent(value, variable, f"{variable.name}.{membership.label}")
            for value in values
        ]
    else:
        quantized = [
            to_fixed(value, f"{variable.name}.{membership.label}") for value in values
        ]
    return "{ " + ", ".join(map(str, quantized)) + f", {kind} }}"


def render_tables(fis: FIS) -> str:
    for variable in fis.inputs:
        to_fixed(variable.lower, f"{variable.name} lower range")
        to_fixed(variable.upper, f"{variable.name} upper range")
        to_fixed(variable.upper - variable.lower, f"{variable.name} range span")

    lines = [
        "/* Generated from system.fis by generate_fuzzy_tables.py; do not edit. */",
        "#ifndef IA2_FUZZYTABLES_H",
        "#define IA2_FUZZYTABLES_H",
        "",
        '#include "fuzzystructs.h"',
        "",
        f"#define FUZZY_INPUT_COUNT   {len(fis.inputs)}u",
        f"#define FUZZY_OUTPUT_COUNT  {len(fis.outputs)}u",
        f"#define FUZZY_RULE_COUNT   {len(fis.rules)}u",
        "",
        "/* Input ranges and membership parameters use hundredths. */",
        "static const int16_t input_min[FUZZY_INPUT_COUNT] =",
        "  { " + ", ".join(str(to_fixed(v.lower, f"{v.name} lower range")) for v in fis.inputs) + " };",
        "static const int16_t input_span[FUZZY_INPUT_COUNT] =",
        "  { " + ", ".join(str(to_fixed(v.upper - v.lower, f"{v.name} range span")) for v in fis.inputs) + " };",
        "static const uint8_t input_mf_count[FUZZY_INPUT_COUNT] =",
        "  { " + ", ".join(f"{len(v.memberships)}u" for v in fis.inputs) + " };",
        "",
        "static const FuzzyMF input_mfs[FUZZY_INPUT_COUNT][FUZZY_MAX_INPUT_MFS] =",
        "{",
    ]

    for variable in fis.inputs:
        lines.append(
            f"  {{ /* {c_identifier(variable.name)}: "
            f"[{variable.lower}, {variable.upper}] */"
        )
        rows = [f"    {c_mf(membership, False, variable)}," for membership in variable.memberships]
        rows.extend(
            "    { 0, 0, 0, 0, FUZZY_TRIANGLE },"
            for _ in range(MAX_INPUT_MFS - len(variable.memberships))
        )
        if rows:
            rows[-1] = rows[-1].rstrip(",")
        lines.extend(rows)
        lines.append("  },")
    lines[-1] = lines[-1].rstrip(",")
    lines.extend(
        [
            "};",
            "",
            "/* Output membership parameters are normalized to 0..100. */",
            "static const uint8_t output_mf_count[FUZZY_OUTPUT_COUNT] =",
            "  { " + ", ".join(f"{len(v.memberships)}u" for v in fis.outputs) + " };",
            "",
            "static const FuzzyMF output_mfs[FUZZY_OUTPUT_COUNT][FUZZY_MAX_OUTPUT_MFS] =",
            "{",
        ]
    )

    for variable in fis.outputs:
        lines.append(f"  {{ /* {c_identifier(variable.name)}: normalized 0..100 */")
        rows = [f"    {c_mf(membership, True, variable)}," for membership in variable.memberships]
        rows.extend(
            "    { 0, 0, 0, 0, FUZZY_TRIANGLE },"
            for _ in range(MAX_OUTPUT_MFS - len(variable.memberships))
        )
        if rows:
            rows[-1] = rows[-1].rstrip(",")
        lines.extend(rows)
        lines.append("  },")
    lines[-1] = lines[-1].rstrip(",")
    lines.extend(["};", "", "static const FuzzyRule fuzzy_rules[FUZZY_RULE_COUNT] =", "{"])

    for rule in fis.rules:
        antecedent = list(rule.antecedent) + [0] * (MAX_INPUTS - len(rule.antecedent))
        consequent = list(rule.consequent) + [0] * (MAX_OUTPUTS - len(rule.consequent))
        lines.append(
            "  { { "
            + ", ".join(map(str, antecedent))
            + " }, { "
            + ", ".join(map(str, consequent))
            + " } },"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines.extend(["};", "", "#endif /* IA2_FUZZYTABLES_H */", ""])
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Generate fuzzytables.h from the actual system.fis file."
    )
    parser.add_argument("--fis", type=Path, default=DEFAULT_FIS, help="source FIS file")
    parser.add_argument(
        "--output", type=Path, default=DEFAULT_OUTPUT, help="generated C header path"
    )
    args = parser.parse_args(argv)

    try:
        fis = parse_fis(args.fis.read_text(encoding="utf-8"))
        generated = render_tables(fis)
        args.output.write_text(generated, encoding="utf-8")
    except (OSError, ValueError, OverflowError) as exc:
        parser.error(str(exc))

    print(f"Generated {args.output} from {args.fis} ({len(fis.rules)} rules)")
    return 0


if __name__ == "__main__":
    sys.exit(main())