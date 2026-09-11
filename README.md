# Codex Skills Repo

This repo contains reusable Codex skills plus a small set of repo helpers for validation and packaging.

## Skills

- `ga4-event-tracking` - Add, review, or update GA4 event tracking on HTML sites with data attributes and a reusable JavaScript tracker.
- `waifu2x` - Upscale one image or a folder of images with `waifu2x-ncnn-vulkan`.

## Pets

- `cherry-bunny` - A cherry-hood bunny Codex pet with a sticker-cartoon style.
- `miku` - A Hatsune Miku-inspired Codex pet.
- `white-big-ear-dog` - 白色大耳狗, a white floppy-eared puppy with a pink blanket; version 2 includes 16 looking directions.

## Layout

- `skills/` - Skill sources. Each skill includes `SKILL.md` and may also include `agents/`, `references/`, and `assets/`.
- `pets/` - Codex pet sources. Copy a pet folder into `~/.codex/pets/` to install it locally.
- `scripts/` - Repo helper scripts for validation and packaging.
- `dist/` - Generated `.skill` archives created by `scripts/package.py`.

## Workflow

1. Edit the skill source in `skills/<skill-name>/`.
2. Validate the skill frontmatter and naming:
   - Unix-like shell: `./scripts/validate.sh <skill-name>`
   - Direct Python: `python ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py skills/<skill-name>`
3. Package the skill into `dist/<skill-name>.skill`:
   - Unix-like shell: `./scripts/package.sh <skill-name>`
   - Direct Python: `python scripts/package.py <skill-name>`

## Install

- Copy `skills/<skill-name>/` into `~/.codex/skills/`.
- Or distribute the packaged archive from `dist/` and extract it into `~/.codex/skills/`.
- Copy `pets/<pet-name>/` into `~/.codex/pets/`.

## Notes

- The shell wrappers are convenience commands for Bash or similar environments.
- Replace `~/.codex` with your `CODEX_HOME` path if you use a non-default Codex directory.
- `scripts/package.py` is the repo's canonical packaging implementation.
