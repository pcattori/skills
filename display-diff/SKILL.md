---
name: display-diff
description: Use when showing a diff or highlighting exactly what changed in a file.
---

# Display diff

Render diffs with [render-diff.py](scripts/render-diff.py) instead of writing
diff HTML or Markdown by hand. Pass the edits as JSON on stdin, in display order.
The script groups them by file, numbers them across files, and highlights
changed words.

```sh
python3 scripts/render-diff.py --out /tmp/diff.html <<'EOF'
[
  {"file": "/repo/docs/backup.md", "label": "Retention", "check": "new",
   "old": "- **Keep backups for 7 days.**",
   "new": "- **Keep backups for 30 days.**"},
  {"file": "/repo/docs/backup.md", "label": "Restore checks", "check": "new",
   "old": "",
   "new": "- **Verify restored data before restarting the service.**"}
]
EOF
```

- **One item per semantic change:** a line diff of a whole file can pair
  unrelated blocks. Put a block and its replacement in one item, and give a new
  neighboring block its own.
- **Exact text:** copy `old` and `new` exactly, including indentation. Leave
  `old` empty for an addition and `new` empty for a deletion.
- **Check:** use `"new"` for an edit already made and `"old"` for a proposed
  one. The script confirms that text is in the file. If a check fails, re-read
  the file and fix the text; don't drop the check.

Run the script from this skill's directory or by its full path. Show the HTML
file with an HTML renderer, searching for one if none is loaded, and measure
the page first if the renderer needs a height. Without a renderer, use
`--format md` and include the output.
