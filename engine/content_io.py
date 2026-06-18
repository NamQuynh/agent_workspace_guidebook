from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import yaml


class ContentFormatError(ValueError):
    """Raised when content files do not match the expected file shape."""


def read_yaml_mapping(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        data = yaml.safe_load(handle) or {}
    if not isinstance(data, dict):
        raise ContentFormatError(f"{path} must contain a mapping")
    return data


def read_json_mapping(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict):
        raise ContentFormatError(f"{path} must contain a JSON object")
    return data


def read_markdown_with_frontmatter(path: Path) -> tuple[dict[str, Any], str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ContentFormatError(f"{path} is missing YAML frontmatter")
    end_marker = text.find("\n---", 4)
    if end_marker == -1:
        raise ContentFormatError(f"{path} has unclosed YAML frontmatter")
    frontmatter_text = text[4:end_marker]
    frontmatter = yaml.safe_load(frontmatter_text) or {}
    if not isinstance(frontmatter, dict):
        raise ContentFormatError(f"{path} frontmatter must contain a mapping")
    body = text[end_marker + 4 :].strip()
    return frontmatter, body
