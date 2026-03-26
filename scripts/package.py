#!/usr/bin/env python3
"""
Package a skill folder into a .skill zip archive under dist/.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


def resolve_skill_path(root_dir: Path, skill_input: str) -> Path:
    candidate = Path(skill_input)
    if candidate.parts and ("/" in skill_input or "\\" in skill_input):
        return (root_dir / candidate).resolve()
    return (root_dir / "skills" / skill_input).resolve()


def package_skill(skill_path: Path, output_dir: Path) -> Path:
    skill_md = skill_path / "SKILL.md"
    if not skill_path.is_dir():
        raise FileNotFoundError(f"Skill directory not found: {skill_path}")
    if not skill_md.is_file():
        raise FileNotFoundError(f"SKILL.md not found in: {skill_path}")

    output_dir.mkdir(parents=True, exist_ok=True)
    archive_path = output_dir / f"{skill_path.name}.skill"

    with ZipFile(archive_path, "w", compression=ZIP_DEFLATED) as archive:
        for file_path in sorted(skill_path.rglob("*")):
            if file_path.is_file():
                archive.write(file_path, file_path.relative_to(skill_path.parent))

    return archive_path


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Package a skill folder into dist/<skill-name>.skill",
    )
    parser.add_argument("skill", help="Skill name or path relative to the repo root")
    parser.add_argument(
        "--output-dir",
        default="dist",
        help="Output directory relative to the repo root (default: dist)",
    )
    args = parser.parse_args()

    root_dir = Path(__file__).resolve().parent.parent
    skill_path = resolve_skill_path(root_dir, args.skill)
    output_dir = (root_dir / args.output_dir).resolve()

    try:
        archive_path = package_skill(skill_path, output_dir)
    except FileNotFoundError as exc:
        print(exc, file=sys.stderr)
        return 1

    print(f"Packaged {skill_path.name} -> {archive_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
