#!/usr/bin/env python3
"""Generate report12/system.fis from system.rules and an MF template.

The rules file supplies variable names, membership labels, numeric ranges, and
the rule table. Membership-function shapes are not described there, so they are
preserved from the existing FIS template by matching membership labels.

Run ``python3 generate_fis.py`` from any directory to regenerate the adjacent
``system.fis``. Use ``--help`` to select alternate input/output files.
"""

from __future__ import annotations

import argparse
import math
import re
import sys
from dataclasses import dataclass
from pathlib import Path


SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_RULES = SCRIPT_DIR / "system.rules"
DEFAULT_TEMPLATE = SCRIPT_DIR / "system.fis"
DEFAULT_OUTPUT = SCRIPT_DIR / "system.fis"

DECLARATION_RE = re.compile(
    r"^\s*([A-Za-z_]\w*)\s*:=\s*\{([^}]+)}\s*"
    r"\[\s*([^,\]]+)\s*,\s*([^\]]+)\s*]\s*$"
)
SECTION_RE = re.compile(r"(?m)^\[([^\]\r\n]+)]\s*$")
NAME_RE = re.compile(r"(?m)^\s*Name\s*=\s*'([^']+)'\s*$")
MF_RE = re.compile(
    r"^(?P<indent>\s*)MF\d+\s*=\s*'(?P<label>[^']+)'\s*:\s*"
    r"'(?P<kind>[^']+)'\s*,\s*(?P<params>.+?)\s*$"
)


@dataclass(frozen=True)
class Variable:
    name: str
    labels: tuple[str, ...]
    lower: float
    upper: float


@dataclass(frozen=True)
class RuleSpec:
    inputs: tuple[Variable, ...]
    outputs: tuple[Variable, ...]
    rules: tuple[tuple[tuple[str, ...], tuple[str, ...]], ...]


@dataclass(frozen=True)
class Section:
    name: str
    header: str
    body: str


def _number(text: str, context: str) -> float:
    try:
        value = float(text.strip())
    except ValueError as exc:
        raise ValueError(f"invalid number {text!r} in {context}") from exc
    if not math.isfinite(value):
        raise ValueError(f"non-finite number {text!r} in {context}")
    return value


def _parse_declarations(lines: list[str]) -> list[Variable]:
    declarations: list[Variable] = []
    for line_number, line in enumerate(lines, 1):
        match = DECLARATION_RE.match(line)
        if not match:
            continue

        name, labels_text, lower_text, upper_text = match.groups()
        labels = tuple(label.strip() for label in labels_text.split(","))
        if not labels or any(not label for label in labels):
            raise ValueError(f"line {line_number}: empty membership label in {name}")
        if len({label.casefold() for label in labels}) != len(labels):
            raise ValueError(f"line {line_number}: duplicate membership label in {name}")

        lower = _number(lower_text, f"range for {name}")
        upper = _number(upper_text, f"range for {name}")
        if lower >= upper:
            raise ValueError(f"line {line_number}: range for {name} must be increasing")
        declarations.append(Variable(name, labels, lower, upper))

    if not declarations:
        raise ValueError("no variable declarations found in the rules file")
    if len({item.name.casefold() for item in declarations}) != len(declarations):
        raise ValueError("variable names must be unique (ignoring case)")
    return declarations


def _table_columns(
    lines: list[str], declarations: list[Variable]
) -> tuple[list[int], list[int]]:
    by_name = {item.name.casefold(): item for item in declarations}
    for line in lines:
        parts = line.split("|")
        matches = [
            (index, by_name[part.strip().casefold()])
            for index, part in enumerate(parts)
            if part.strip().casefold() in by_name
        ]
        if len(matches) != len(declarations):
            continue
        if {item.name.casefold() for _, item in matches} != set(by_name):
            continue

        groups: list[list[tuple[int, Variable]]] = []
        for match in matches:
            if not groups or match[0] != groups[-1][-1][0] + 1:
                groups.append([])
            groups[-1].append(match)
        if len(groups) == 2:
            input_columns = [column for column, _ in groups[0]]
            output_columns = [column for column, _ in groups[1]]
            return input_columns, output_columns

    raise ValueError(
        "could not find a table header with separate input and output columns"
    )


def parse_rules(text: str) -> RuleSpec:
    """Parse declarations, table columns, and labeled rules from system.rules."""
    lines = text.splitlines()
    declarations = _parse_declarations(lines)
    input_columns, output_columns = _table_columns(lines, declarations)
    by_name = {item.name.casefold(): item for item in declarations}

    # Column indexes identify which declared variables are inputs and outputs.
    header = next(
        line.split("|")
        for line in lines
        if len(
            [part for part in line.split("|") if part.strip().casefold() in by_name]
        )
        == len(declarations)
        and len(_groups_for_line(line, by_name)) == 2
    )
    inputs = tuple(by_name[header[column].strip().casefold()] for column in input_columns)
    outputs = tuple(
        by_name[header[column].strip().casefold()] for column in output_columns
    )

    table_rules: list[tuple[int, tuple[str, ...], tuple[str, ...]]] = []
    for line_number, line in enumerate(lines, 1):
        parts = line.split("|")
        if len(parts) <= max([1, *input_columns, *output_columns]):
            continue
        try:
            rule_number = int(parts[1].strip())
        except (IndexError, ValueError):
            continue

        antecedents = tuple(parts[column].strip() for column in input_columns)
        consequents = tuple(parts[column].strip() for column in output_columns)
        for variable, label in zip(inputs, antecedents):
            if label.casefold() not in {item.casefold() for item in variable.labels}:
                raise ValueError(
                    f"line {line_number}, rule {rule_number}: unknown label "
                    f"{label!r} for input {variable.name}"
                )
        for variable, label in zip(outputs, consequents):
            if label.casefold() not in {item.casefold() for item in variable.labels}:
                raise ValueError(
                    f"line {line_number}, rule {rule_number}: unknown label "
                    f"{label!r} for output {variable.name}"
                )
        table_rules.append((rule_number, antecedents, consequents))

    if not table_rules:
        raise ValueError("no numbered rules found in the table")
    numbers = [number for number, _, _ in table_rules]
    if len(numbers) != len(set(numbers)):
        raise ValueError("rule numbers in the table must be unique")
    if sorted(numbers) != list(range(1, len(numbers) + 1)):
        raise ValueError("rule numbers must run consecutively from 1")

    table_rules.sort(key=lambda rule: rule[0])
    return RuleSpec(
        inputs,
        outputs,
        tuple((antecedents, consequents) for _, antecedents, consequents in table_rules),
    )


def _groups_for_line(line: str, by_name: dict[str, Variable]) -> list[list[int]]:
    matches = [
        index
        for index, part in enumerate(line.split("|"))
        if part.strip().casefold() in by_name
    ]
    groups: list[list[int]] = []
    for index in matches:
        if not groups or index != groups[-1][-1] + 1:
            groups.append([])
        groups[-1].append(index)
    return groups


def _split_sections(text: str) -> tuple[str, list[Section]]:
    matches = list(SECTION_RE.finditer(text))
    if not matches:
        raise ValueError("the FIS template has no sections")

    preamble = text[: matches[0].start()]
    sections = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        sections.append(
            Section(match.group(1).strip(), text[match.start() : match.end()], text[match.end() : end])
        )
    return preamble, sections


def _replace_property(body: str, property_name: str, value: str) -> str:
    pattern = re.compile(rf"(?m)^(\s*{re.escape(property_name)}\s*=).*$")
    body, count = pattern.subn(rf"\g<1>{value}", body, count=1)
    if count != 1:
        raise ValueError(f"FIS section is missing {property_name}")
    return body


def _format_number(value: float) -> str:
    if value.is_integer():
        return str(int(value))
    return f"{value:.12g}"


def _update_variable_section(section: Section, variable: Variable) -> Section:
    body = _replace_property(
        section.body,
        "Range",
        f"[{_format_number(variable.lower)} {_format_number(variable.upper)}]",
    )
    body = _replace_property(body, "NumMFs", str(len(variable.labels)))

    mf_templates: dict[str, tuple[str, str, str, str]] = {}
    retained_lines: list[str] = []
    insert_at: int | None = None
    for line in body.splitlines(keepends=True):
        match = MF_RE.match(line.rstrip("\r\n"))
        if not match:
            retained_lines.append(line)
            continue
        label = match.group("label")
        key = label.casefold()
        if key in mf_templates:
            raise ValueError(f"duplicate MF label {label!r} in section {section.name}")
        if insert_at is None:
            insert_at = len(retained_lines)
        newline = "\r\n" if line.endswith("\r\n") else "\n" if line.endswith("\n") else ""
        mf_templates[key] = (
            match.group("indent"),
            match.group("kind"),
            match.group("params").strip(),
            newline,
        )

    if insert_at is None:
        raise ValueError(f"section {section.name} has no membership functions to use as templates")

    missing = [label for label in variable.labels if label.casefold() not in mf_templates]
    if missing:
        raise ValueError(
            f"section {section.name} has no MF shape for label(s): {', '.join(missing)}"
        )

    newline = next((entry[3] for entry in mf_templates.values() if entry[3]), "\n")
    new_mfs = []
    for index, label in enumerate(variable.labels, 1):
        indent, kind, params, ending = mf_templates[label.casefold()]
        new_mfs.append(
            f"{indent}MF{index}='{label}':'{kind}',{params}{ending or newline}"
        )

    retained_lines[insert_at:insert_at] = new_mfs
    return Section(section.name, section.header, "".join(retained_lines))


def _update_system_section(
    section: Section, input_count: int, output_count: int, rule_count: int
) -> Section:
    body = _replace_property(section.body, "NumInputs", str(input_count))
    body = _replace_property(body, "NumOutputs", str(output_count))
    body = _replace_property(body, "NumRules", str(rule_count))
    return Section(section.name, section.header, body)


def generate_fis(rules_text: str, template_text: str) -> str:
    """Build FIS text using rule declarations and labeled MF templates."""
    spec = parse_rules(rules_text)
    preamble, sections = _split_sections(template_text)

    system_sections = [section for section in sections if section.name.casefold() == "system"]
    if len(system_sections) != 1:
        raise ValueError("FIS template must contain exactly one [System] section")
    rules_sections = [section for section in sections if section.name.casefold() == "rules"]
    if len(rules_sections) != 1:
        raise ValueError("FIS template must contain exactly one [Rules] section")

    input_sections = [
        section for section in sections if re.fullmatch(r"Input\d+", section.name, re.I)
    ]
    output_sections = [
        section for section in sections if re.fullmatch(r"Output\d+", section.name, re.I)
    ]
    if len(input_sections) != len(spec.inputs):
        raise ValueError(
            f"template has {len(input_sections)} inputs but rules declare {len(spec.inputs)}"
        )
    if len(output_sections) != len(spec.outputs):
        raise ValueError(
            f"template has {len(output_sections)} outputs but rules declare {len(spec.outputs)}"
        )

    input_sections.sort(key=lambda section: int(re.search(r"\d+", section.name).group())) # type: ignore
    output_sections.sort(key=lambda section: int(re.search(r"\d+", section.name).group())) # type: ignore
    variable_sections = list(zip(input_sections, spec.inputs)) + list(
        zip(output_sections, spec.outputs)
    )

    updated_by_name: dict[str, Section] = {}
    for section, variable in variable_sections:
        name_match = NAME_RE.search(section.body)
        if not name_match:
            raise ValueError(f"section {section.name} is missing its Name property")
        if name_match.group(1).casefold() != variable.name.casefold():
            raise ValueError(
                f"template section {section.name} is named {name_match.group(1)!r}; "
                f"rules expect {variable.name!r} in this position"
            )
        updated_by_name[section.name.casefold()] = _update_variable_section(section, variable)

    input_indices = [
        {label.casefold(): index for index, label in enumerate(variable.labels, 1)}
        for variable in spec.inputs
    ]
    output_indices = [
        {label.casefold(): index for index, label in enumerate(variable.labels, 1)}
        for variable in spec.outputs
    ]
    rule_lines = []
    for antecedents, consequents in spec.rules:
        antecedent_indices = [
            indices[label.casefold()] for indices, label in zip(input_indices, antecedents)
        ]
        consequent_indices = [
            indices[label.casefold()] for indices, label in zip(output_indices, consequents)
        ]
        rule_lines.append(
            f"{' '.join(map(str, antecedent_indices))}, "
            f"{' '.join(map(str, consequent_indices))} (1) : 1"
        )

    result_sections = []
    for section in sections:
        if section.name.casefold() == "system":
            section = _update_system_section(
                section, len(spec.inputs), len(spec.outputs), len(spec.rules)
            )
        elif section.name.casefold() == "rules":
            section = Section(section.name, section.header, "\n" + "\n".join(rule_lines) + "\n")
        else:
            section = updated_by_name.get(section.name.casefold(), section)
        result_sections.append(section.header + section.body)

    generated = preamble + "".join(result_sections)
    return generated if generated.endswith("\n") else generated + "\n"


def build_argument_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Generate a Mamdani FIS from a .rules table. Membership-function "
            "shapes are copied from the matching labels in a FIS template."
        )
    )
    parser.add_argument("--rules", type=Path, default=DEFAULT_RULES, help="source rules file")
    parser.add_argument(
        "--template",
        type=Path,
        default=DEFAULT_TEMPLATE,
        help="existing FIS used for system settings and MF shapes",
    )
    parser.add_argument(
        "--output", type=Path, default=DEFAULT_OUTPUT, help="path for generated FIS"
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_argument_parser()
    args = parser.parse_args(argv)
    try:
        rules_text = args.rules.read_text(encoding="utf-8")
        template_text = args.template.read_text(encoding="utf-8")
        generated = generate_fis(rules_text, template_text)
        args.output.write_text(generated, encoding="utf-8")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(f"Generated {args.output} from {args.rules} ({generated.count('(1) : 1')} rules)")
    return 0


if __name__ == "__main__":
    sys.exit(main())