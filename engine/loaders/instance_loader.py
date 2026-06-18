from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

from engine.content_io import read_markdown_with_frontmatter, read_yaml_mapping


@dataclass(frozen=True)
class GuidebookInstance:
    root: Path
    program: dict[str, Any]
    navigation: dict[str, Any]
    brand: dict[str, Any]
    stages: dict[str, dict[str, Any]]
    gates: dict[str, dict[str, Any]]
    steps: dict[str, dict[str, Any]]
    step_bodies: dict[str, str]


def load_instance(app_root: Path, instance_id: str) -> GuidebookInstance:
    instance_root = app_root / "instances" / instance_id
    program = read_yaml_mapping(instance_root / "config" / "program.yaml")
    navigation = read_yaml_mapping(instance_root / "config" / "navigation.yaml")
    brand = read_yaml_mapping(instance_root / "brand" / "brand.yaml")
    stages = _load_yaml_directory(instance_root / "content" / "stages")
    gates = _load_yaml_directory(instance_root / "content" / "gates")
    steps: dict[str, dict[str, Any]] = {}
    step_bodies: dict[str, str] = {}

    for path in sorted((instance_root / "content" / "steps").glob("*.md")):
        frontmatter, body = read_markdown_with_frontmatter(path)
        steps[frontmatter["id"]] = frontmatter
        step_bodies[frontmatter["id"]] = body

    return GuidebookInstance(
        root=instance_root,
        program=program,
        navigation=navigation,
        brand=brand,
        stages=stages,
        gates=gates,
        steps=steps,
        step_bodies=step_bodies,
    )


def _load_yaml_directory(directory: Path) -> dict[str, dict[str, Any]]:
    entities: dict[str, dict[str, Any]] = {}
    for path in sorted(directory.glob("*.yaml")):
        entity = read_yaml_mapping(path)
        entities[entity["id"]] = entity
    return entities
