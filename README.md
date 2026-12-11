# Skills

| Skill                                          | Adapted from                                                                                                      | What it does                                                    |
| ---------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------- |
| [`align`](skills/align/)                       | [`mattpocock/grilling`](https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling)              | Runs a decision interview for a plan, design, or idea           |
| [`branch-retell`](skills/branch-retell/)       |                                                                                                                   | Rewrites a branch's commits into a history reviewers can follow |
| [`consult`](skills/consult/)                   | [`tstack/council`](https://github.com/t3dotgg/tstack/tree/main/skills/council)                                    | Gets independent review from other models                       |
| [`lang`](skills/lang/)                         |                                                                                                                   | Language defaults, testing conventions, and simplifying tools   |
| [`make-it-so`](skills/make-it-so/)             |                                                                                                                   | Builds shaped work on its own, from pitch to a reviewed branch  |
| [`me`](skills/me/)                             |                                                                                                                   | Personal information, such as my identity and online profiles   |
| [`pr-comments`](skills/pr-comments/)           | [`tstack/leaving-pr-comments`](https://github.com/t3dotgg/tstack/tree/main/skills/leaving-pr-comments)            | Writes and signs PR comments posted on your behalf              |
| [`pr-create`](skills/pr-create/)               | [`tstack/file-pr`](https://github.com/t3dotgg/tstack/tree/main/skills/file-pr)                                    | Opens PRs and writes their titles and descriptions              |
| [`pr-full`](skills/pr-full/)                   | [`tstack/full-stop`](https://github.com/t3dotgg/tstack/tree/main/skills/full-stop)                                | Owns a change from implementation through a merge-ready PR      |
| [`pr-proof`](skills/pr-proof/)                 |                                                                                                                   | Proves a change works and reports the evidence                  |
| [`pr-tend`](skills/pr-tend/)                   | [`tstack/babysit-pr`](https://github.com/t3dotgg/tstack/tree/main/skills/babysit-pr)                              | Addresses review feedback and monitors review and CI            |
| [`pr-triage`](skills/pr-triage/)               |                                                                                                                   | Gives a take and proposed action for each open PR comment       |
| [`retro`](skills/retro/)                       | [`mattpocock/retro`](https://github.com/mattpocock/skills/tree/main/skills/engineering/retro)                     | Spots session friction and skill gaps                           |
| [`riff`](skills/riff/)                         |                                                                                                                   | Proposes alternatives to a name, idea, or phrasing              |
| [`shape`](skills/shape/)                       | [Shape Up](https://basecamp.com/shapeup)                                                                          | Shapes work into spec changes and a pitch before it's built     |
| [`simplicity`](skills/simplicity/)             | [`pstack` principles](https://github.com/cursor/plugins/tree/main/pstack/skills)                                  | Pares plans, designs, and changes down to the essentials        |
| [`skill-install`](skills/skill-install/)       |                                                                                                                   | Installs, updates, and removes skills in `~/.agents/skills`     |
| [`skill-write`](skills/skill-write/)           |                                                                                                                   | Authors and organizes agent skills                              |
| [`spec`](skills/spec/)                         | [`mattpocock/domain-modeling`](https://github.com/mattpocock/skills/tree/main/skills/engineering/domain-modeling) | Defines domain language and behavioral contracts                |
| [`teach`](skills/teach/)                       |                                                                                                                   | Teaches a topic or unfamiliar work from first principles        |
| [`write-for-humans`](skills/write-for-humans/) |                                                                                                                   | Writes Markdown that people can scan                            |

## Settings

Some skills read settings from your global instructions, under a heading named
for the skill. Each setting overrides that skill's default; leave out any you
don't need. Put them in the file your harness always loads, like
`~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`, or `~/.pi/agent/AGENTS.md`:

```markdown
## Skill settings

Each overrides that skill's default.

### make-it-so

- **Revision reviewer:** GPT Sol.
- **Critique reviewers:** Gemini Neon and Claude Opus.
- **CI review gates:** in repos with a `.coderabbit.yaml`, CodeRabbit. Run it
  locally with the `coderabbit` CLI.
```

| Skill        | Setting            | Default                                |
| ------------ | ------------------ | -------------------------------------- |
| `make-it-so` | Revision reviewer  | `consult`'s default reviewer           |
| `make-it-so` | Critique reviewers | None, so the Critique stage is skipped |
| `make-it-so` | CI review gates    | None                                   |
