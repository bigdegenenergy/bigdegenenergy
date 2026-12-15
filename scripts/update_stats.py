#!/usr/bin/env python3
"""Refresh <!-- LTS-STATS:START/END --> in README.md and hero SVGs from local /api/state."""

import argparse
import datetime as dt
import json
import re
import subprocess
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
SVGS = [ROOT / "assets/hero-dark.svg", ROOT / "assets/hero-light.svg"]


def fetch_state(url: str = "http://127.0.0.1:8088/api/state") -> dict:
    with urllib.request.urlopen(url, timeout=10) as r:
        return json.loads(r.read().decode())


def build_table_body(state: dict) -> str:
    me = (state.get("leaderboard") or {}).get("me") or {}
    hard = (state.get("hardest") or {}).get("me") or {}
    rank = me.get("rank", "?")
    pts = f"{int(me.get('points') or 0):,}"
    solves = f"{int(me.get('solves') or 0):,}"
    refuted = f"{int(me.get('refuted') or 0):,}"
    reds = f"{int(me.get('reduction_steps') or 0):,}"
    h_rank = hard.get("rank", "?")
    h_lvl = hard.get("level", 100)
    h_prob = hard.get("hardest_problem") or "Level 100 solve"
    return (
        "| Metric | Value |\n"
        "| --- | ---: |\n"
        f"| Left to Solve Overall Rank | **#{rank}** (`{pts}` pts) |\n"
        f"| Hardest Solved Rank | **#{h_rank}** (`Level {h_lvl}` — {h_prob}) |\n"
        f"| Merged Solves | `{solves}` |\n"
        f"| Merged Refutations / Disproofs | `{refuted}` |\n"
        f"| Merged Reduction Steps | `{reds}` |\n"
        "| Verified Archive (`bigdegenenergy/solves`) | Checksummed in `SHA256SUMS` / `index.json` |"
    )


def update_svgs(state: dict) -> bool:
    me = (state.get("leaderboard") or {}).get("me") or {}
    hard = (state.get("hardest") or {}).get("me") or {}
    line1 = f"#{me.get('rank', 2)} Left to Solve · {int(me.get('points') or 0):,} pts"
    line2 = f"{int(me.get('solves') or 0):,}+ solves · #{hard.get('rank', 5)} Hardest (L{hard.get('level', 100)})"
    changed = False
    for svg in SVGS:
        if not svg.exists():
            continue
        old = svg.read_text()
        new = re.sub(r"#\d+ Left to Solve · [0-9,]+ pts", line1, old)
        new = re.sub(r"[0-9,]+\+ solves · #\d+ Hardest \(L\d+\)", line2, new)
        if new != old:
            svg.write_text(new)
            changed = True
    return changed


def sync(push: bool = False) -> int:
    state = fetch_state()
    text = README.read_text()
    new_body = build_table_body(state)
    m = re.search(r"<!-- LTS-STATS:START -->\n(.*?)\n\n<sub>", text, flags=re.S)
    old_body = m.group(1) if m else ""
    svg_changed = update_svgs(state)
    readme_changed = new_body != old_body
    if readme_changed:
        now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
        block = (
            "<!-- LTS-STATS:START -->\n"
            f"{new_body}\n\n"
            f"<sub>Last synced: {now} from [lefttosolve.com](https://lefttosolve.com/contributors).</sub>\n"
            "<!-- LTS-STATS:END -->"
        )
        updated = re.sub(
            r"<!-- LTS-STATS:START -->.*?<!-- LTS-STATS:END -->",
            block,
            text,
            flags=re.S,
        )
        README.write_text(updated)
    if not (readme_changed or svg_changed):
        print("No stat changes; skipping commit/push")
        return 0
    print("Updated README.md and hero SVGs")
    if push:
        subprocess.run(
            ["git", "-C", str(ROOT), "add", "README.md", "assets/hero-dark.svg", "assets/hero-light.svg"],
            check=True,
        )
        diff = subprocess.run(["git", "-C", str(ROOT), "diff", "--cached", "--quiet"])
        if diff.returncode != 0:
            me = (state.get("leaderboard") or {}).get("me") or {}
            msg = f"Update stats: #{me.get('rank', '?')} ({int(me.get('points') or 0):,} pts, {int(me.get('solves') or 0):,} solves)"
            subprocess.run(["git", "-C", str(ROOT), "commit", "-m", msg], check=True)
            subprocess.run(["git", "-C", str(ROOT), "push", "origin", "HEAD"], check=True)
            print("Committed and pushed:", msg)
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--push", action="store_true", help="Commit and push if stats changed")
    args = ap.parse_args()
    return sync(push=args.push)


if __name__ == "__main__":
    raise SystemExit(main())
