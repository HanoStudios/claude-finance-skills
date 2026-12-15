#!/usr/bin/env python3
"""Build the ZIP files for the Claude app.

    python3 tools/build_zips.py

Creates:
    dist/finance-skills-all-in-one.zip   all 10 skills as one plugin  (Claude app: Add > Upload plugin)
    dist/skills/<skill-name>.zip         one skill per ZIP              (Claude app: Add > Upload skill)

Structure (what the Claude app expects):
    plugin ZIP:  finance-skills/.claude-plugin/plugin.json, finance-skills/skills/<name>/SKILL.md, ...
    skill ZIP:   <name>/SKILL.md (+ the skill's helper files), the folder name = the skill's `name`

The ZIPs are reproducible: same files in, same bytes out (fixed timestamps, sorted entries).
"""
import os
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
DIST = ROOT / "dist"
PLUGIN_DIR_NAME = "finance-skills"
FIXED_TIME = (2026, 12, 15, 0, 0, 0)
SKIP = {".DS_Store", "__pycache__", "Thumbs.db"}


def files_under(folder):
    for path in sorted(folder.rglob("*")):
        if path.is_file() and not any(part in SKIP for part in path.parts) and not path.name.endswith(".pyc"):
            yield path


def add(zf, path, arcname):
    info = zipfile.ZipInfo(arcname, date_time=FIXED_TIME)
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = (0o755 if os.access(path, os.X_OK) else 0o644) << 16
    zf.writestr(info, path.read_bytes())


def build_skill_zips():
    out = DIST / "skills"
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("*.zip"):
        old.unlink()
    names = []
    for skill in sorted(p for p in SKILLS.iterdir() if (p / "SKILL.md").is_file()):
        with zipfile.ZipFile(out / f"{skill.name}.zip", "w") as zf:
            for f in files_under(skill):
                add(zf, f, f"{skill.name}/{f.relative_to(skill).as_posix()}")
        names.append(skill.name)
    return names


def build_plugin_zip():
    target = DIST / "finance-skills-all-in-one.zip"
    parts = [ROOT / ".claude-plugin" / "plugin.json", ROOT / ".claude-plugin" / "icon.png", ROOT / "README.md", ROOT / "LICENSE"]
    with zipfile.ZipFile(target, "w") as zf:
        for f in parts:
            add(zf, f, f"{PLUGIN_DIR_NAME}/{f.relative_to(ROOT).as_posix()}")
        for f in files_under(SKILLS):
            add(zf, f, f"{PLUGIN_DIR_NAME}/{f.relative_to(ROOT).as_posix()}")
    return target


if __name__ == "__main__":
    names = build_skill_zips()
    plugin = build_plugin_zip()
    print(f"Built {len(names)} skill ZIPs in dist/skills/: {', '.join(names)}")
    print(f"Built all-in-one plugin ZIP: {plugin.relative_to(ROOT)}")
