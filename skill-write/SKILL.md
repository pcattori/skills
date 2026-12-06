---
name: skill-write
description: Author and organize agent skills. Use when creating, editing, splitting, merging, or renaming a skill or its supporting files.
---

# Write a skill

A skill is read by two audiences: the agent deciding whether to load it, and a
human maintaining it. Write for both: an accurate trigger for the agent, and a
body a person can scan without their eyes glazing over; load the
`write-for-humans` skill to write it.

## Naming and layout

- **Group by prefix:** give related skills a shared prefix when there are several
  in one domain (`pr-`, `lang-`, `skill-`). Name each after the word you'd
  actually type to ask for it.
- **Generic first, specific on top:** keep conventions specific to one host or
  company, like GitLab quick actions for assigning reviewers, in their own skill
  layered on a generic one like `pr-create`.
- **Own skill or reference file:** split material into its own skill when the
  parent's description would have to list its cases for the agent to find it.
  A `toolchains` skill covering TypeScript and HTML became `lang-typescript` and
  `lang-html`.
- **Files:** follow the [Agent Skills spec](https://agentskills.io/specification):
  `<name>/SKILL.md`, plus `references/` for docs the agent reads, `assets/` for
  templates and other files it uses in output, and `scripts/` for code it runs.
- **Scripts:** write standard-library Python that runs on the system `python3`
  (3.9 on macOS). Check it with `ruff` and `basedpyright` at their defaults, as the
  editor does; if a fix needs a newer Python, rewrite the code instead.

## Description

List the distinct cases that should load the skill:
`Use when <case>, <case>, or <case>.` Give each case once; synonyms for the same
case add load without adding reach. Include the words you actually speak or type, but
don't summarize the body. Cases are what the user asks for, like
`Use when the user says 'shape'…`; other skills
[load it by name](#loading-other-skills), not by matching its description.

Open with a subject (`<Subject>. Use when …`) only when the cases don't make it
obvious, such as a skill named after a project, or one that adds a convention
like attribution to an everyday task.

## Body

- **Only what changes behavior:** cut instructions the agent would follow anyway.
- **Capabilities, not products:** name what the agent needs ("inline HTML", "the
  question tool") and what to do without it, not the product or tool that
  provides it. Products should document their own tools.
- **Autonomy needs limits:** a skill that lets the agent act on its own states
  what the request authorizes, when to ask, and how it ends.

## Warm cache

Keep a short local copy of linked material only when the agent will need it
often and looking it up is expensive; then the skill acts as a warm cache for
what matters most to its task.

Spend the skill's words on what no lookup would turn up: unwritten conventions,
the reasons behind choices, and gotchas the docs don't mention.

## Loading other skills

Point to another skill by name and purpose, as in "load the `spec` skill to
record it". It works wherever the skills are installed, and costs nothing until
it's followed.

## Verify

Check that every relative link and `#anchor` pointing into a skill you changed
still resolves by running [check-links.py](scripts/check-links.py).
