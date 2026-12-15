#!/usr/bin/env python3
"""Check every skill, the plugin files and every ZIP. Standard library only.

    python3 tests/validate.py            # checks skills + manifests + ZIPs in dist/
    python3 tests/validate.py --pdf      # also renders a test PDF with make_pdf.py (needs reportlab)

Exit code 0 = all good.
"""
import json
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPECTED = [  # the 10 skills, ranked (same order as README and the guide)
    "portfolio-report", "portfolio-xray", "valuation", "diversify", "stress-test",
    "stock-deep-dive", "catch-me-up", "bull-vs-bear", "money-calendar", "dashboard",
]
NOT_ADVICE = "This is information, not financial advice. I decide myself."
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
errors, passed = [], 0


def check(ok, msg):
    global passed
    if ok:
        passed += 1
    else:
        errors.append(msg)


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    fields = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            fields[k.strip()] = v.strip()
    return fields


# 1. Skills
found = sorted(p.name for p in (ROOT / "skills").iterdir() if p.is_dir())
check(found == sorted(EXPECTED), f"skills folder should hold exactly the 10 skills, found {found}")
for name in EXPECTED:
    md = ROOT / "skills" / name / "SKILL.md"
    check(md.is_file(), f"{name}: SKILL.md missing")
    if not md.is_file():
        continue
    text = md.read_text(encoding="utf-8")
    fm = frontmatter(text)
    check(fm is not None, f"{name}: frontmatter must start on line 1 with ---")
    if not fm:
        continue
    check(set(fm) == {"name", "description"}, f"{name}: frontmatter should have only name + description, has {sorted(fm)}")
    check(fm.get("name") == name, f"{name}: name field '{fm.get('name')}' must equal folder name")
    check(bool(NAME_RE.match(fm.get("name", ""))) and len(fm["name"]) <= 64, f"{name}: bad name format")
    d = fm.get("description", "")
    check(0 < len(d) <= 200, f"{name}: description must be 1-200 chars (app limit), is {len(d)}")
    check("<" not in d and ">" not in d, f"{name}: description must not contain < or >")
    check(not d.startswith(("'", '"')) or d.endswith(d[0]), f"{name}: unbalanced quotes in description")
    check(NOT_ADVICE in text, f"{name}: the not-advice line is missing")
    check("READ-ONLY" in text or "read-only" in text, f"{name}: read-only rule missing")
    check(re.search(r"[Cc]heck", text) is not None, f"{name}: check step missing")
    check(len(text.splitlines()) >= 40, f"{name}: instructions look too short")
    # every file the skill mentions must exist inside the skill folder
    for ref in re.findall(r"`((?:scripts|templates|reference)/[\w.\-/]+)`", text):
        check((md.parent / ref).is_file(), f"{name}: mentions {ref} but the file is missing")

# shared helper copies must be identical
pairs = [("portfolio-report/scripts/make_pdf.py", "stock-deep-dive/scripts/make_pdf.py"),
         ("portfolio-xray/reference/scenario-assumptions.md", "stress-test/reference/scenario-assumptions.md")]
for a, b in pairs:
    check((ROOT / "skills" / a).read_bytes() == (ROOT / "skills" / b).read_bytes(), f"{a} and {b} differ")

# 2. Plugin + marketplace manifests
plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
check(plugin.get("name") == "finance-skills", "plugin.json name")
check(not plugin["name"].startswith(("claude-", "anthropic-")), "plugin name must not start with claude-/anthropic-")
check(all(k in market for k in ("name", "owner", "plugins")), "marketplace.json needs name, owner, plugins")
check("name" in market.get("owner", {}), "marketplace owner needs a name")
entry = market["plugins"][0]
check(entry.get("name") == plugin["name"], "marketplace entry name must equal plugin.json name")
check(entry.get("source") == "./", "marketplace entry source should be ./ (repo root is the plugin)")
check(not (ROOT / "bin").exists(), "no top-level bin/ folder (the Claude app refuses plugins with one)")
for f in ("README.md", "LICENSE", "INSTALL-PROMPT.md"):
    check((ROOT / f).is_file(), f"{f} missing")

# 3. ZIPs
dist = ROOT / "dist"
for name in EXPECTED:
    z = dist / "skills" / f"{name}.zip"
    check(z.is_file(), f"dist/skills/{name}.zip missing (run tools/build_zips.py)")
    if not z.is_file():
        continue
    with zipfile.ZipFile(z) as zf:
        check(zf.testzip() is None, f"{z.name}: corrupt")
        names = zf.namelist()
        check(f"{name}/SKILL.md" in names, f"{z.name}: must contain {name}/SKILL.md (folder at top level)")
        check(all(n.startswith(f"{name}/") for n in names), f"{z.name}: everything must sit inside {name}/")
        src = sorted(p.relative_to(ROOT / "skills").as_posix() for p in (ROOT / "skills" / name).rglob("*")
                     if p.is_file() and p.name != ".DS_Store" and "__pycache__" not in p.parts)
        check(sorted(names) == src, f"{z.name}: out of date with skills/{name} (rebuild)")
        check(zf.read(f"{name}/SKILL.md") == (ROOT / "skills" / name / "SKILL.md").read_bytes(), f"{z.name}: SKILL.md out of date")
allz = dist / "finance-skills-all-in-one.zip"
check(allz.is_file(), "all-in-one ZIP missing")
if allz.is_file():
    with zipfile.ZipFile(allz) as zf:
        names = zf.namelist()
        check(zf.testzip() is None, "all-in-one ZIP corrupt")
        check("finance-skills/.claude-plugin/plugin.json" in names, "all-in-one: plugin.json must be at finance-skills/.claude-plugin/plugin.json")
        check(sum(n.endswith(".claude-plugin/plugin.json") for n in names) == 1, "all-in-one: exactly one plugin.json")
        for name in EXPECTED:
            check(f"finance-skills/skills/{name}/SKILL.md" in names, f"all-in-one: {name} missing")
            check(zf.read(f"finance-skills/skills/{name}/SKILL.md") == (ROOT / "skills" / name / "SKILL.md").read_bytes(),
                  f"all-in-one: {name} out of date")
        check(json.loads(zf.read("finance-skills/.claude-plugin/plugin.json")) == plugin, "all-in-one: plugin.json out of date")
        check(not any(n.startswith("finance-skills/bin/") for n in names), "all-in-one: no bin/ folder allowed")

# 4. Optional: render a PDF with the helper
if "--pdf" in sys.argv:
    with tempfile.TemporaryDirectory() as tmp:
        src = ROOT / "skills/portfolio-report/templates/report-template.md"
        out = Path(tmp) / "t.pdf"
        r = subprocess.run([sys.executable, str(ROOT / "skills/portfolio-report/scripts/make_pdf.py"), str(src), str(out)],
                           capture_output=True, text=True)
        check(r.returncode == 0 and out.is_file() and out.read_bytes()[:5] == b"%PDF-", f"make_pdf failed: {r.stderr[-400:]}")

print(f"{passed} checks passed, {len(errors)} failed")
for e in errors:
    print("  FAIL:", e)
sys.exit(1 if errors else 0)
