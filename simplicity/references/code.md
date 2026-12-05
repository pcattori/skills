# Simplicity in code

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
  to fix. Judge what they flag on its merits. Driving the numbers down for their
  own sake is like chasing 100% test coverage: past the knee, it costs more than
  it gains. Load the skill for the code's language, like `lang-typescript`, to
  find a tool that reports them.
