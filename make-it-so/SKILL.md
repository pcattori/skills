---
name: make-it-so
description: Use when the user says 'make it so' or asks you to build shaped work on your own, from its pitch to a reviewed branch.
---

# Make it so

Build shaped work on your own, from its pitch to a working, reviewed branch.
The user isn't watching, so don't stop before a working version exists.

## Authority

The request authorizes you to:

- **Commit** on a branch named for the work.
- **Edit the spec** where the build shows it's wrong, in its own commit. This
  replaces the `spec` skill's rule to ask first.
- **Test** through the caller's interface, including browser automation, even
  where project files say to ask first.

Ask only when an action needs authority you don't have. Otherwise decide, log,
and keep going. Never push or open a PR.

## Start

1. Read the pitch at `~/.work/<repo>/<slug>/pitch.md` and the spec diff it
   names.
2. Load the `spec` skill to implement against the spec, the `simplicity` skill
   to hold to the appetite, and the `decisions` skill to log as you go.
3. Create the branch from the commit that holds the shaped spec.

## Build

If part of the pitch can't work as shaped, find a way rather than stop: cut it,
work around it, or change the spec. Prefer the change with the smallest reach,
like a workaround in internals over a spec change, unless there's a strong
reason.

## Review in rounds

1. **Revision:** knock out the obvious issues with one reviewer before
   involving more. Consult the default reviewer twice in parallel: once with
   no particular focus and once with a focus on simplicity. Save slower models
   for critique.
2. **Critique:** consult the extra reviewers your instructions name, and run
   the CI review gates they name locally. Load a gate's skill, if it has one,
   to weigh its findings. Skip this stage if they name none.

Don't let the perfect be the enemy of the good. Move on from a stage after 3
rounds, or sooner once a round turns up nothing you fix.

Decide each finding yourself:

- **Fix** bugs, spec violations, and flaws in the design you built.
- **Decline** nits, hardening beyond the pitch, and growth in scope.
- **Defer** what's real but outside the appetite, or needs the user's call.

## Before handoff

Check the work against the pitch and the spec:

- Every rule and tripwire has a passing test through the caller's interface.
- The appetite's bounds hold.
- Every P0 to P2 change has a row in the log.
- Reasons a future reader needs, like a rabbit hole's workaround, are in code
  comments where they apply, and the rows cite them in `evidence`.

Fix what you can, log the rest as `deferred`, and commit.

## Hand off

Report the branch, the test results, and the deferred rows, P0 first.
