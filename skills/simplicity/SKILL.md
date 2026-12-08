---
name: simplicity
description: Use when the user says 'simplicity', asks why something can't be simpler, wants a plan, design, or change pared down, or reviews one for complexity it doesn't need.
---

# Simplicity

Aim every plan, design, and change at the smallest thing that solves the core
case. This applies to what gets built as much as to how.

## Stop where returns diminish

Picture features rising with complexity along a logarithmic growth curve. The
first features cost only a little complexity, then each one after costs more.
Aim for the knee of that curve, where it starts to flatten, and be skeptical
of keeping features past it in scope.

Radical simplicity goes further and questions features before the knee too.
Reserve it for when the user asks.

## Hold to the appetite

The appetite is how much complexity the work is worth. When none is stated,
assume the smallest that handles the core case.

Raise it only when you learn the core case itself is harder than expected. A
hard edge case is a reason to cut the case, not to grow the appetite.

## Ask "why can't we just…?"

Before evaluating the solution, start from the core cases and known
constraints. Use the pitch if there is one. What do you expect to be
straightforward? What would be hard in any viable implementation? Where the
solution is more complex than you expected, name a simpler alternative and ask
what rules it out. Keep the extra complexity only if you can name the
requirement or constraint it serves. Hypotheticals don't count.

## Fail loudly outside the appetite

Make cases outside the appetite fail loudly with their own error instead of
supporting them halfway. In a project with a spec, record them as limits.

## Use fewer moving parts

Fewer concepts, options, and moving parts make a change easier to review, test,
and undo. Offer one way to do each thing. Wait for a second case to exist before
generalizing for it.

## Flag only unneeded complexity

When reviewing someone else's work, report only complexity that the work
doesn't need. For each finding, name the simpler alternative and what it gives
up. Leave complexity that serves a stated requirement alone, and skip style.

## Simplicity in code

Before reading the code, load the `lang` skill and run the tools in the
Simplifying section for its language.

- **Subtract before you add:** remove dead code, redundant checks, and unused
  options first, then build on the smaller base.

- **Make the change easy, then make the easy change:** refactor the code a new
  requirement touches until the requirement fits as if it had been there from
  the start, then add it. Redesign, don't bolt it on. Carry the
  change through types, docs, and tests.

- **Leave unrelated code alone:** refactor freely where the requirement lands,
  but make no drive-by refactors, renames, or reformatting elsewhere.

- **You aren't gonna need it (YAGNI):** add no guards, parsers, options, or
  interfaces for cases that don't exist yet, like a plug-in interface with one
  implementation.

- **Don't turn measures into targets (Goodhart's law):** complexity scores and
  reports of unused or duplicated code show where to look, not necessarily what
  to fix. Judge what they flag on its merits. Like test coverage, past the knee
  they cost more to lower than they gain.
