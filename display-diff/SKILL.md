---
name: display-diff
description: Use when showing a diff or highlighting exactly what changed in a file.
---

# Display diff

Render one change as a readable diff. Preserve the exact file text, including
punctuation and indentation.

Choose one layout:

- **[Inline](assets/inline.html):** For small edits, show shared text once and
  mark only the removed and added spans.
- **[Stacked](assets/stacked.html):** When an inline diff makes either version
  hard to read, put the old `−` rows above the new `+` rows and highlight only
  the changed spans within them. For a pure addition or deletion, show only
  the rows that exist, without highlighting individual spans.

Prefer inline HTML. Include the [shared style tag](assets/style.html) once
per HTML document. Fill the chosen snippet with HTML-escaped file text and
repeat rows as needed to preserve line breaks. Search for an HTML renderer if
one isn't loaded. If unavailable, use a fenced Markdown `diff` block with
`-` for removals and `+` for additions.
