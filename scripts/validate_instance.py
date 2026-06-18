from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

import yaml
from jsonschema import Draft202012Validator, FormatChecker


ROOT = Path(__file__).resolve().parents[1]
SCHEMA_DIR = ROOT / "core_contracts" / "schemas"
PATTERN_REGISTRY = ROOT / "core_contracts" / "pattern_registry.yaml"
PRODUCTION_BLOCKED_STATUSES = {"draft", "pending_content"}


class ValidationFailure(Exception):
    pass


def read_yaml(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        data = yaml.safe_load(handle) or {}
    if not isinstance(data, dict):
        raise ValidationFailure(f"{path} must contain a mapping")
    return data


def read_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict):
        raise ValidationFailure(f"{path} must contain a JSON object")
    return data


def read_markdown_frontmatter(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValidationFailure(f"{path} is missing YAML frontmatter")
    end_marker = text.find("\n---", 4)
    if end_marker == -1:
        raise ValidationFailure(f"{path} has unclosed YAML frontmatter")
    frontmatter = text[4:end_marker]
    data = yaml.safe_load(frontmatter) or {}
    if not isinstance(data, dict):
        raise ValidationFailure(f"{path} frontmatter must contain a mapping")
    return data


def validate_schema(name: str, data: dict[str, Any]) -> None:
    schema = read_json(SCHEMA_DIR / f"{name}.schema.json")
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = sorted(validator.iter_errors(data), key=lambda error: list(error.path))
    if errors:
        messages = []
        for error in errors:
            location = ".".join(str(part) for part in error.path) or "<root>"
            messages.append(f"{name}: {location}: {error.message}")
        raise ValidationFailure("\n".join(messages))


def collect_yaml_files(directory: Path) -> list[Path]:
    if not directory.exists():
        return []
    return sorted(directory.glob("*.yaml"))


def collect_step_files(directory: Path) -> list[Path]:
    if not directory.exists():
        return []
    return sorted(directory.glob("*.md"))


def fail_on_duplicates(label: str, values: list[str]) -> None:
    seen: set[str] = set()
    duplicates = sorted({value for value in values if value in seen or seen.add(value)})
    if duplicates:
        raise ValidationFailure(f"duplicate {label}: {', '.join(duplicates)}")


def fail_on_blocked_status(path: Path, data: dict[str, Any], mode: str) -> None:
    if mode == "production" and data.get("status") in PRODUCTION_BLOCKED_STATUSES:
        raise ValidationFailure(f"{path} has status {data['status']} and cannot ship to production")


def validate_instance(instance_root: Path, mode: str) -> list[str]:
    instance_root = instance_root.resolve()
    if not instance_root.exists():
        raise ValidationFailure(f"instance not found: {instance_root}")

    messages: list[str] = []

    program = read_yaml(instance_root / "config" / "program.yaml")
    navigation = read_yaml(instance_root / "config" / "navigation.yaml")
    brand = read_yaml(instance_root / "brand" / "brand.yaml")
    patterns = read_yaml(PATTERN_REGISTRY).get("patterns", {})
    pattern_ids = set(patterns.keys())

    validate_schema("program", program)
    validate_schema("navigation", navigation)
    validate_schema("brand", brand)
    fail_on_blocked_status(instance_root / "config" / "program.yaml", program, mode)
    fail_on_blocked_status(instance_root / "brand" / "brand.yaml", brand, mode)

    guideline_path = instance_root / brand["guideline_reference"]
    if not guideline_path.exists():
        raise ValidationFailure(f"missing brand guideline reference: {guideline_path}")

    stage_files = collect_yaml_files(instance_root / "content" / "stages")
    gate_files = collect_yaml_files(instance_root / "content" / "gates")
    step_files = collect_step_files(instance_root / "content" / "steps")

    stages = {path: read_yaml(path) for path in stage_files}
    gates = {path: read_yaml(path) for path in gate_files}
    steps = {path: read_markdown_frontmatter(path) for path in step_files}

    for path, data in stages.items():
        validate_schema("stage", data)
        fail_on_blocked_status(path, data, mode)
    for path, data in gates.items():
        validate_schema("gate", data)
        fail_on_blocked_status(path, data, mode)
    for path, data in steps.items():
        validate_schema("step", data)
        fail_on_blocked_status(path, data, mode)

    stage_ids = {data["id"] for data in stages.values()}
    gate_ids = {data["id"] for data in gates.values()}
    step_ids = {data["id"] for data in steps.values()}
    nav_items = navigation["items"]
    nav_ids = [item["id"] for item in nav_items]
    nav_routes = [item["route"] for item in nav_items]

    fail_on_duplicates("stage id", list(stage_ids))
    fail_on_duplicates("gate id", list(gate_ids))
    fail_on_duplicates("step id", list(step_ids))
    fail_on_duplicates("navigation id", nav_ids)
    fail_on_duplicates("route", nav_routes)

    if program["default_route"] not in set(nav_routes):
        raise ValidationFailure(f"default_route does not exist in navigation: {program['default_route']}")

    for item in nav_items:
        page_type = item["page_type"]
        content_ref = item.get("content_ref")
        children = item.get("children", [])
        if page_type == "stage_overview" and content_ref not in stage_ids:
            raise ValidationFailure(f"navigation item {item['id']} references missing stage {content_ref}")
        if page_type == "step_workspace" and content_ref not in step_ids:
            raise ValidationFailure(f"navigation item {item['id']} references missing step {content_ref}")
        for child in children:
            if child not in stage_ids and child not in step_ids:
                raise ValidationFailure(f"navigation item {item['id']} has missing child {child}")

    for path, stage in stages.items():
        for step_ref in stage["step_refs"]:
            if step_ref not in step_ids:
                raise ValidationFailure(f"{path} references missing step {step_ref}")
        for gate_ref in stage["gate_refs"]:
            if gate_ref not in gate_ids:
                raise ValidationFailure(f"{path} references missing gate {gate_ref}")
        for pattern in stage.get("patterns", []):
            if pattern not in pattern_ids:
                raise ValidationFailure(f"{path} uses unknown pattern {pattern}")

    for path, step in steps.items():
        if step["stage_ref"] not in stage_ids:
            raise ValidationFailure(f"{path} references missing stage {step['stage_ref']}")
        if step["id"] not in stages_by_step_ref(stages).get(step["stage_ref"], set()):
            raise ValidationFailure(f"{path} is not listed in its stage step_refs")
        next_step = step.get("next_step_ref")
        if next_step is not None and next_step not in step_ids:
            raise ValidationFailure(f"{path} references missing next_step_ref {next_step}")
        for pattern in step["patterns"]:
            if pattern not in pattern_ids:
                raise ValidationFailure(f"{path} uses unknown pattern {pattern}")

    messages.append(f"validated instance: {instance_root.name}")
    messages.append(f"mode: {mode}")
    messages.append(f"stages: {len(stage_ids)}")
    messages.append(f"gates: {len(gate_ids)}")
    messages.append(f"steps: {len(step_ids)}")
    return messages


def stages_by_step_ref(stages: dict[Path, dict[str, Any]]) -> dict[str, set[str]]:
    mapping: dict[str, set[str]] = {}
    for stage in stages.values():
        mapping[stage["id"]] = set(stage["step_refs"])
    return mapping


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a guidebook instance.")
    parser.add_argument("instance", type=Path)
    parser.add_argument("--mode", choices=["local", "production"], default="local")
    args = parser.parse_args()

    try:
        messages = validate_instance(args.instance, args.mode)
    except ValidationFailure as exc:
        print(f"validation failed:\n{exc}", file=sys.stderr)
        return 1

    for message in messages:
        print(message)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
