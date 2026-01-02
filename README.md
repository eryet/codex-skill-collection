# Codex Skills Repo

This repo contains multiple Codex skills and helpers to validate and package them.

## Layout

- `skills/` - Skill sources (each skill has `SKILL.md`, plus assets/references as needed)
- `dist/` - Packaged `.skill` output
- `scripts/` - Helper scripts for validation and packaging

## Workflow

1. Edit the skill source in `skills/<skill-name>/`.
2. Validate a skill:
   - `./scripts/validate.sh <skill-name>`
3. Package a skill:
   - `./scripts/package.sh <skill-name>`

## Install

- Copy the skill folder in `skills/<skill-name>/` into `~/.codex/skills/`, or
- Use the packaged file in `dist/`.
