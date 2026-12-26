#!/usr/bin/env python3
"""Validate every skill in skills/<name>/ against schema/skill.schema.json."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ALLOWED_SLUG_CHARS = set("abcdefghijklmnopqrstuvwxyz0123456789-")
NODE_ID_CHARS = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_")
NODE_OPENERS = ("[", "(", "{")
ARROWS = ("-->", "---", "-.->", "==>")


def strip_quotes(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in ('"', "'"):
        return value[1:-1]
    return value


def is_valid_slug(name: str, min_len: int, max_len: int) -> bool:
    if not (min_len <= len(name) <= max_len):
        return False
    if name.startswith("-") or name.endswith("-") or "--" in name:
        return False
    return all(ch in ALLOWED_SLUG_CHARS for ch in name)


def is_valid_semver(version: str) -> bool:
    parts = version.split(".")
    return len(parts) == 3 and all(p.isdigit() for p in parts)


def parse_frontmatter(lines: list[str]) -> tuple[dict[str, str], int, list[str]]:
    errors: list[str] = []
    if not lines or lines[0].strip() != "---":
        return {}, 0, ["missing opening YAML frontmatter delimiter '---'"]

    end_idx = -1
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx == -1:
        return {}, 0, ["missing closing YAML frontmatter delimiter '---'"]

    fields: dict[str, str] = {}
    in_metadata = False
    for raw in lines[1:end_idx]:
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if raw.startswith(" ") or raw.startswith("\t"):
            if in_metadata and ":" in stripped:
                key, val = stripped.split(":", 1)
                fields[f"metadata.{key.strip()}"] = strip_quotes(val)
            continue
        in_metadata = False
        if ":" not in stripped:
            errors.append(f"malformed frontmatter line: {stripped}")
            continue
        key, val = stripped.split(":", 1)
        key = key.strip()
        if key == "metadata" and not val.strip():
            in_metadata = True
        else:
            fields[key] = strip_quotes(val)

    return fields, end_idx + 1, errors


def parse_markdown_sections(lines: list[str]) -> tuple[str, list[str], dict[str, str]]:
    title = ""
    section_order: list[str] = []
    section_lines: dict[str, list[str]] = {}
    current_section: str | None = None
    in_code_fence = False

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code_fence = not in_code_fence
        if not in_code_fence:
            if line.startswith("# ") and not title:
                title = line[2:].strip()
                continue
            if line.startswith("## "):
                heading = line[3:].strip()
                current_section = heading
                section_order.append(heading)
                section_lines.setdefault(heading, [])
                continue
        if current_section is not None:
            section_lines[current_section].append(line)

    sections = {k: "\n".join(v).strip() for k, v in section_lines.items()}
    return title, section_order, sections


def extract_node_id(token: str) -> str | None:
    part = token.strip()
    if not part:
        return None
    if part.startswith("|"):
        end_pipe = part.find("|", 1)
        if end_pipe == -1:
            return None
        part = part[end_pipe + 1 :].strip()
    idx = 0
    while idx < len(part) and part[idx] in NODE_ID_CHARS:
        idx += 1
    if idx == 0:
        return None
    node_id = part[:idx]
    rest = part[idx:]
    if rest and rest[0] not in NODE_OPENERS and not rest[0].isspace():
        return None
    return node_id


def parse_mermaid_flow(flow_text: str) -> tuple[bool, int, list[str]]:
    errors: list[str] = []
    lines = flow_text.splitlines()
    start = -1
    end = -1
    for i, line in enumerate(lines):
        if line.strip() == "```mermaid":
            start = i + 1
            break
    if start == -1:
        return False, 0, ["example.md Flow section missing ```mermaid block"]

    for i in range(start, len(lines)):
        if lines[i].strip() == "```":
            end = i
            break
    if end == -1:
        return False, 0, ["example.md Flow section has unclosed ```mermaid block"]

    block = [ln.strip() for ln in lines[start:end] if ln.strip() and not ln.strip().startswith("%%")]
    if not block:
        return False, 0, ["example.md mermaid block is empty"]

    header = block[0]
    if not (header.startswith("flowchart ") or header.startswith("graph ")):
        errors.append(f"mermaid block must start with 'flowchart' or 'graph', got {header!r}")

    nodes: set[str] = set()
    for ln in block[1:]:
        if ln.startswith(("classDef ", "class ", "style ", "linkStyle ", "subgraph ", "end")):
            continue
        if "<" in ln and ">" in ln and "-->" not in ln:
            errors.append(f"avoid HTML tags in mermaid line: {ln}")
        segments = [ln]
        for arrow in ARROWS:
            next_segments: list[str] = []
            for seg in segments:
                next_segments.extend(seg.split(arrow))
            segments = next_segments
        for seg in segments:
            node_id = extract_node_id(seg)
            if node_id:
                nodes.add(node_id)

    return len(errors) == 0, len(nodes), errors


def validate_example(example_path: Path, schema: dict) -> list[str]:
    errors: list[str] = []
    if not example_path.is_file():
        return ["missing example.md"]

    text = example_path.read_text(encoding="utf-8")
    if not text.strip():
        return ["example.md is empty"]

    if "<!--" in text:
        errors.append("HTML comment marker '<!--' found in example.md")

    props = schema["properties"]
    expected_sections: list[str] = props["example_sections"]["required"]
    title, section_order, sections = parse_markdown_sections(text.splitlines())

    if not title:
        errors.append("example.md missing level-1 heading '# Example: /<name>'")
    if section_order != expected_sections:
        errors.append(
            f"example.md level-2 sections must be {expected_sections} in order, got {section_order}"
        )
    for sec in expected_sections:
        if sec in sections and not sections[sec]:
            errors.append(f"example.md section '## {sec}' is empty")

    if "Flow" in sections and sections["Flow"]:
        ok_flow, box_count, flow_errs = parse_mermaid_flow(sections["Flow"])
        errors.extend(flow_errs)
        box_rules = props["flow_box_count"]
        if ok_flow and not (box_rules["minimum"] <= box_count <= box_rules["maximum"]):
            errors.append(
                f"example.md flowchart box count {box_count} outside "
                f"[{box_rules['minimum']}, {box_rules['maximum']}]"
            )

    return errors


def validate_skill_dir(skill_dir: Path, schema: dict) -> tuple[bool, int, list[str]]:
    errors: list[str] = []
    skill_path = skill_dir / "SKILL.md"
    example_path = skill_dir / "example.md"

    if not skill_path.is_file():
        return False, 0, ["missing SKILL.md"]

    text = skill_path.read_text(encoding="utf-8")
    word_count = len(text.split())
    lines = text.splitlines()

    props = schema["properties"]
    expected_sections: list[str] = props["sections"]["required"]

    fields, body_start, fm_errors = parse_frontmatter(lines)
    errors.extend(fm_errors)

    name = fields.get("name", "")
    description = fields.get("description", "")
    version = fields.get("metadata.version", "")

    name_rules = props["name"]
    if not name:
        errors.append("frontmatter missing 'name'")
    elif not is_valid_slug(name, name_rules["minLength"], name_rules["maxLength"]):
        errors.append(f"invalid slug name: {name!r}")
    elif name != skill_dir.name:
        errors.append(f"frontmatter name {name!r} does not match folder {skill_dir.name!r}")

    desc_rules = props["description"]
    if not description:
        errors.append("frontmatter missing 'description'")
    else:
        if not (desc_rules["minLength"] <= len(description) <= desc_rules["maxLength"]):
            errors.append(
                f"description length {len(description)} outside "
                f"[{desc_rules['minLength']}, {desc_rules['maxLength']}]"
            )
        if not description.startswith("Use when "):
            errors.append("description must start with 'Use when '")
        if "Not for " not in description:
            errors.append("description must include 'Not for '")

    if not version:
        errors.append("frontmatter missing 'metadata.version'")
    elif not is_valid_semver(version):
        errors.append(f"invalid semver metadata.version: {version!r}")

    title, section_order, sections = parse_markdown_sections(lines[body_start:])
    if not title:
        errors.append("missing level-1 heading '# /<name>: ...'")
    elif name and not title.startswith(f"/{name}"):
        errors.append(f"level-1 heading must start with '/{name}', got {title!r}")

    if section_order != expected_sections:
        errors.append(
            f"level-2 sections must be {expected_sections} in order, got {section_order}"
        )
    for sec in expected_sections:
        if sec in sections and not sections[sec]:
            errors.append(f"section '## {sec}' is empty")

    wc_rules = props["word_count"]
    if not (wc_rules["minimum"] <= word_count <= wc_rules["maximum"]):
        errors.append(
            f"word count {word_count} outside [{wc_rules['minimum']}, {wc_rules['maximum']}]"
        )

    if "<!--" in text:
        errors.append("HTML comment marker '<!--' found in SKILL.md")

    errors.extend(validate_example(example_path, schema))
    return len(errors) == 0, word_count, errors


def main(argv: list[str]) -> int:
    repo_root = Path(__file__).resolve().parent.parent
    schema_path = repo_root / "schema" / "skill.schema.json"
    schema = json.loads(schema_path.read_text(encoding="utf-8"))

    if len(argv) > 1:
        skill_dirs = [Path(arg).resolve() for arg in argv[1:]]
    else:
        skills_root = repo_root / "skills"
        if not skills_root.is_dir():
            print("FAIL: skills/ directory not found", file=sys.stderr)
            return 1
        skill_dirs = sorted(
            p for p in skills_root.iterdir() if p.is_dir() and not p.name.startswith(".")
        )

    if not skill_dirs:
        print("FAIL: no skill directories found", file=sys.stderr)
        return 1

    failures = 0
    for skill_dir in skill_dirs:
        ok, words, errs = validate_skill_dir(skill_dir, schema)
        if ok:
            print(f"PASS  {skill_dir.name} ({words} words)")
        else:
            failures += 1
            print(f"FAIL  {skill_dir.name} ({words} words)")
            for err in errs:
                print(f"  - {err}")

    total = len(skill_dirs)
    passed = total - failures
    print(f"\nChecked {total} skill(s): {passed} passed, {failures} failed.")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
