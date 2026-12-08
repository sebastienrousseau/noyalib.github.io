#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Keep the site-wide front matter keys in every page.

The layouts are the anonymous "syntax" theme: the site name, logo, links,
owner and footer copy all come from front matter, because ssg passes no
config keys to templates. web/site-keys.toml is the one place they are set;
this writes them into every page under web/content/ (--write) or fails when
a page is missing one or carries a different value (--check, run by
`make web`).

    python3 scripts/site-keys.py --check
    python3 scripts/site-keys.py --write
"""

from __future__ import annotations

import json
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KEYS = ROOT / "web" / "site-keys.toml"
CONTENT = ROOT / "web" / "content"


def line(key: str, value: str) -> str:
    """A front matter line; JSON string quoting is valid YAML."""
    return f"{key}: {json.dumps(value, ensure_ascii=False)}"


def sync(path: Path, keys: dict[str, str], write: bool) -> list[str]:
    """Returns the drift in one page, rewriting it when asked."""
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return [f"{path}: no front matter"]
    end = text.index("\n---\n", 4)
    lines = text[4:end].split("\n")
    drift = []
    for key, value in keys.items():
        want = line(key, value)
        found = [i for i, l in enumerate(lines) if l.startswith(f"{key}:")]
        if not found:
            drift.append(f"{path.relative_to(ROOT)}: missing {key}")
            lines.append(want)
        elif lines[found[0]] != want:
            drift.append(f"{path.relative_to(ROOT)}: {key} differs")
            lines[found[0]] = want
    if write and drift:
        path.write_text("---\n" + "\n".join(lines) + text[end:], encoding="utf-8")
    return drift


def main() -> int:
    write = "--write" in sys.argv[1:]
    keys = {k: str(v) for k, v in tomllib.loads(KEYS.read_text(encoding="utf-8")).items()}
    drift = []
    for page in sorted(CONTENT.rglob("*.md")):
        drift += sync(page, keys, write)
    if drift and not write:
        print("site-keys: pages differ from web/site-keys.toml "
              "(run python3 scripts/site-keys.py --write):")
        for d in drift:
            print(f"  {d}")
        return 1
    print(f"site-keys: {len(keys)} keys in every page"
          + (f" ({len(drift)} written)" if drift else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
