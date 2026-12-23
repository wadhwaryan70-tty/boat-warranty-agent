"""Flags stock AI phrasing in the files people read. Usage: python3 scripts/slop_check.py [paths]"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", ".claude", ".taste-skill", "brief", "node_modules", "api-samples"}
SKIP_FILES = {"CLAUDE.md", "PROMPTS.md"}
BANNED = [
    r"seamless\w*", r"leverag\w+", r"robust\w*", r"streamlin\w+", r"unlock\w*", r"empower\w*",
    r"elevat(?:e|es|ing)", r"delv\w+", r"cutting[- ]edge", r"game[- ]chang\w+", r"revolutioni[sz]\w+",
    r"transformative", r"synerg\w+", r"next[- ]level", r"state[- ]of[- ]the[- ]art", r"in today's",
    r"it(?:'s| is) worth noting", r"in conclusion", r"rest assured", r"great question", r"absolutely!",
    r"completely understand your frustration", r"not just [^.\n]{1,60}\bbut\b",
]
PATTERN = re.compile(r"\u2014|&mdash;|\b(?:" + "|".join(BANNED) + ")", re.I)


def files(args):
    for base in [Path(a) for a in args] or [ROOT]:
        for p in [base] if base.is_file() else sorted(base.rglob("*")):
            if p.is_file() and p.suffix in {".md", ".html", ".txt", ".json"}:
                if p.name not in SKIP_FILES and not SKIP_DIRS & set(p.parts):
                    yield p


hits = 0
for path in files(sys.argv[1:]):
    text = path.read_text(encoding="utf-8", errors="ignore").replace("\u2019", "'")
    for number, line in enumerate(text.splitlines(), 1):
        for match in PATTERN.finditer(line):
            hits += 1
            print(f"{path}:{number}: {match.group(0)!r}")
print(f"{hits} found")
sys.exit(1 if hits else 0)
