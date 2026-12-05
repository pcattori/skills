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

The appetite is how much complexity the work is worth; load the `shape` skill to
set one. When none is stated, assume the smallest that handles the core
case.

Raise it only when you learn the core case itself is harder than expected. A
hard edge case is a reason to cut the case, not to grow the appetite.

## Ask "why can't we just…?"

Before accepting a design, name the simplest alternative and ask what rules it
out. "Why can't we just resubscribe to change a schedule, instead of adding an
update call?" If a real requirement rules it out, keep the complexity and say
which requirement it serves. If only a hypothetical does, take the simpler path.

## Fail loudly outside the appetite

Make cases outside the appetite fail loudly with their own error instead of
supporting them halfway. In a project with a spec, load the `spec` skill to
record them as limits.

## Use fewer moving parts

Fewer concepts, options, and moving parts make a change easier to review, test,
and undo. Offer one way to do each thing. Wait for a second case to exist before
generalizing for it.

## Flag only unneeded complexity

When reviewing someone else's work, report only complexity that the work
doesn't need. For each finding, name the simpler alternative and what it gives
up. Leave complexity that serves a stated requirement alone, and skip style.

## Simplicity in code

When the work is code, also read [references/code.md](references/code.md).
