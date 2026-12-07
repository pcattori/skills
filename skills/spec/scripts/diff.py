#!/usr/bin/env python3
"""Render edits as numbered diff cards grouped by file, as HTML or Markdown.

Reads a JSON array of edits on stdin, in display order:

  [{"file": "/abs/path/spec/limits.md",
    "label": "Private key storage",
    "old": "exact old text, or empty for an addition",
    "new": "exact new text, or empty for a deletion",
    "check": "new"}]

"check" is optional: "new" requires the new text to appear in the file, for
edits already made; "old" requires the old text to appear, for proposed edits.
An empty side always passes. If any check fails, nothing is written.

Usage: diff.py [--start N] [--out FILE] [--format html|md] < edits.json

Edits are numbered S1, S2, … from --start (default 1).
Exits 1 and names each failing edit when a check fails.
"""

from __future__ import annotations

import argparse
import difflib
import html
import json
import os
import re
import subprocess
import sys
import urllib.parse
from typing import cast

e = html.escape

Edit = dict[str, str]
Row = tuple[str, str]  # (" " | "-" | "+", line)
Card = tuple[str, str, list[Row]]  # (number, label, rows)
Group = tuple[str, str, list[Card]]  # (repo path, absolute path, cards)
Seg = tuple[str, list[str], list[str]]  # ("eq" | "chg", old tokens, new tokens)

# Words and whitespace are separate tokens; so are , . ; so "checks" and
# "checks," still match.
TOKEN = re.compile(r"\n|[^\S\n]+|[^\s,.;]+|[,.;]")

CSS = """<style>
  .patch .row { display: grid; grid-template-columns: 1.3em minmax(0, 1fr); padding: 0 10px; background: var(--code-background); font: 13px/1.65 var(--font-mono, monospace); }
  .patch .row:first-child, .patch .remove + .add { padding-top: 7px; }
  .patch .row:last-child, .patch .remove:has(+ .add) { padding-bottom: 7px; }
  .patch .row code { font: inherit; white-space: pre-wrap; overflow-wrap: anywhere; }
  .patch .add, .patch ins { --tone: var(--success); }
  .patch .remove, .patch del { --tone: var(--destructive); }
  .patch .add, .patch .remove { background: color-mix(in srgb, var(--tone) 11%, var(--code-background)); }
  .patch .sign { color: var(--tone, var(--muted-foreground, var(--foreground))); font-weight: 700; }
  .patch ins, .patch del { background: color-mix(in srgb, var(--tone) 31%, transparent); border-radius: 2px; text-decoration: none; -webkit-box-decoration-break: clone; box-decoration-break: clone; }
  h3.file { margin: 32px 0 14px; padding-bottom: 8px; border-bottom: 1px solid var(--border); font-size: 17px; font-weight: 600; }
  h3.file:first-of-type { margin-top: 4px; }
  h3.file .pencil { margin-inline-end: 8px; }
  h3.file a { color: var(--primary); text-decoration: none; }
  h3.file a:hover { text-decoration: underline; }
  .edit { margin: 0 0 14px; border: 1px solid var(--border); border-radius: var(--radius); overflow: hidden; }
  .edit-label { display: flex; align-items: center; gap: 10px; padding: 7px 12px; background: var(--muted); border-bottom: 1px solid var(--border); font-size: 13px; font-weight: 600; }
  .num { display: inline-grid; place-items: center; min-width: 22px; height: 22px; padding: 0 6px; box-sizing: border-box; border-radius: 11px; background: var(--foreground); color: var(--background); font: 600 12px/1 var(--font-sans); }
</style>"""


def line_rows(old: str, new: str) -> list[Row]:
    """Tag each line ' ' (unchanged), '-' (removed), or '+' (added)."""
    a = old.split("\n") if old else []
    b = new.split("\n") if new else []
    rows: list[Row] = []
    matcher = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for op, i1, i2, j1, j2 in matcher.get_opcodes():
        if op == "equal":
            rows += [(" ", t) for t in a[i1:i2]]
        else:
            rows += [("-", t) for t in a[i1:i2]] + [("+", t) for t in b[j1:j2]]
    return rows


def word_sides(old: str, new: str) -> tuple[list[str], list[str]]:
    """Return HTML rows for each side, with changed words wrapped in del/ins."""
    a, b = TOKEN.findall(old), TOKEN.findall(new)
    matcher = difflib.SequenceMatcher(None, a, b, autojunk=False)
    segs: list[Seg] = [
        ("eq" if op == "equal" else "chg", a[i1:i2], b[j1:j2])
        for op, i1, i2, j1, j2 in matcher.get_opcodes()
    ]

    # Absorb tiny unchanged runs between changes so highlights aren't speckled.
    def short(toks: list[str]) -> bool:
        return "\n" not in toks and sum(len(t) for t in toks if t.strip()) <= 3

    k = 1
    while k < len(segs) - 1:
        before, mid, after = segs[k - 1], segs[k], segs[k + 1]
        if mid[0] == "eq" and before[0] == after[0] == "chg" and short(mid[1]):
            merged = (
                "chg",
                before[1] + mid[1] + after[1],
                before[2] + mid[2] + after[2],
            )
            segs[k - 1 : k + 2] = [merged]
        else:
            k += 1

    def side(idx: int, tag: str) -> list[str]:
        rows: list[str] = []
        cur = ""
        for kind, *toks in segs:
            for n, piece in enumerate("".join(toks[idx]).split("\n")):
                if n:
                    rows.append(cur)
                    cur = ""
                if kind == "chg" and piece.strip():
                    body = piece.strip()
                    lead = piece[: len(piece) - len(piece.lstrip())]
                    trail = piece[len(piece.rstrip()) :]
                    cur += f"{e(lead)}<{tag}>{e(body)}</{tag}>{e(trail)}"
                else:
                    cur += e(piece)
        rows.append(cur)
        return rows

    return side(0, "del"), side(1, "ins")


def render_rows(rows: list[Row]) -> str:
    def row(kind: str, sign: str, label: str, inner: str) -> str:
        return (
            f'<div class="row {kind}"><span class="sign" aria-label="{label}">{sign}</span>'
            f"<code>{inner or '&#8203;'}</code></div>"
        )

    out: list[str] = []
    i = 0
    while i < len(rows):
        if rows[i][0] == " ":
            out.append(row("same", " ", "Unchanged", e(rows[i][1])))
            i += 1
            continue
        j = i
        while j < len(rows) and rows[j][0] == "-":
            j += 1
        k = j
        while k < len(rows) and rows[k][0] == "+":
            k += 1
        olds = [t for _, t in rows[i:j]]
        news = [t for _, t in rows[j:k]]
        if olds and news:
            olds, news = word_sides("\n".join(olds), "\n".join(news))
        else:
            olds, news = [e(t) for t in olds], [e(t) for t in news]
        out += [row("remove", "−", "Removed", h) for h in olds]
        out += [row("add", "+", "Added", h) for h in news]
        i = k
    return "".join(out)


def repo_path(path: str) -> str:
    """Path relative to the enclosing Git repository, or the file name."""
    try:
        root = subprocess.run(
            ["git", "-C", os.path.dirname(path), "rev-parse", "--show-toplevel"],
            check=True,
            capture_output=True,
            text=True,
        ).stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return os.path.basename(path)
    return os.path.relpath(path, root)


def check(n: str, edit: Edit) -> str | None:
    side = edit.get("check")
    if side is None:
        return None
    if side not in ("old", "new"):
        return f'{n} {edit["label"]}: "check" must be "old" or "new"'
    text = edit.get(side, "").strip("\n")
    if not text:
        return None
    try:
        with open(edit["file"], encoding="utf-8") as f:
            content = f.read()
    except OSError as err:
        return f"{n} {edit['label']}: {err}"
    if text not in content:
        return f"{n} {edit['label']}: {side} text not found in {edit['file']}"
    return None


def build(edits: list[Edit], start: int) -> tuple[list[Group], list[str]]:
    """Group edits by file in order of first appearance and number them from start."""
    by_file: dict[str, list[Edit]] = {}
    for edit in edits:
        by_file.setdefault(os.path.abspath(edit["file"]), []).append(edit)
    groups: list[Group] = []
    errors: list[str] = []
    n = start - 1
    for path, file_edits in by_file.items():
        cards: list[Card] = []
        for edit in file_edits:
            n += 1
            num = f"S{n}"
            if err := check(num, edit):
                errors.append(err)
            old = edit.get("old", "").strip("\n")
            new = edit.get("new", "").strip("\n")
            cards.append((num, edit["label"], line_rows(old, new)))
        groups.append((repo_path(path), path, cards))
    return groups, errors


def to_html(groups: list[Group]) -> str:
    out = ['<!doctype html><html><head><meta charset="utf-8">', CSS, "</head><body>"]
    for path, abspath, cards in groups:
        href = "file://" + urllib.parse.quote(abspath)
        out.append(
            f'<h3 class="file"><span class="pencil">✏️</span><a href="{href}">{e(path)}</a></h3>'
        )
        for n, label, rows in cards:
            card = (
                f'<section class="edit"><div class="edit-label"><span class="num">{n}</span>{e(label)}</div>'
                f'<div class="patch">{render_rows(rows)}</div></section>'
            )
            out.append(card)
    out.append("</body></html>")
    return "\n".join(out)


def to_md(groups: list[Group]) -> str:
    out: list[str] = []
    for path, abspath, cards in groups:
        out.append(f"### ✏️ [{path}](<{abspath}>)\n")
        for n, label, rows in cards:
            body = "\n".join(tag + text for tag, text in rows)
            out.append(f"**{n}** — **{label}**\n\n```diff\n{body}\n```\n")
    return "\n".join(out)


class Args(argparse.Namespace):
    start: int = 1
    out: str | None = None
    format: str = "html"


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    _ = parser.add_argument(
        "--start", type=int, default=1, help="number of the first edit (default 1)"
    )
    _ = parser.add_argument(
        "--out", help="write here and print the path, instead of stdout"
    )
    _ = parser.add_argument("--format", choices=["html", "md"], default="html")
    args = parser.parse_args(namespace=Args())

    groups, errors = build(cast("list[Edit]", json.load(sys.stdin)), args.start)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    text = to_html(groups) if args.format == "html" else to_md(groups)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            _ = f.write(text)
        print(args.out)
    else:
        _ = sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
