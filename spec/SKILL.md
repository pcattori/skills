---
name: spec
description: Use when the user says 'spec', before any edit to spec/*.md, when refining domain terminology, developing or reviewing a behavioral specification, changing terminology or behavior while prototyping, or implementing against an existing spec.
---

# Spec

Actively refine the domain's language and behavior as you design, prototype, and
implement. Record terms in `spec/glossary.md`, capabilities, rules, and examples
in `spec/behavior.md`, and temporary limits in `spec/scope.md`.

- **Term:** a domain concept with a canonical name and precise meaning.
- **Capability:** a coherent thing a caller can accomplish.
- **Rule:** a guarantee or constraint within a capability.
- **Example:** concrete preconditions, an action, and its expected outcome.
- **Limit:** a deliberate, temporary gap between the intended contract and what's
  built.

## Every spec edit needs approval

Before writing to a spec file, show the change in the
[review format](#review-proposed-changes) and wait for the user to approve it.
That holds however small the edit or whatever prompted it: syncing the spec with
code, fixing review findings, or carrying out an agreed design. Approving a code
change doesn't approve the spec edits that go with it.

If you can't ask the user, as a subagent or delegate, don't edit the spec.
Return the proposed changes using the [Markdown template](assets/review.md)
so they can be presented for approval.

## Review spec changes during design

Read the existing spec at the start of a design discussion. Use its glossary
and behavior to challenge assumptions and check for concrete spec changes as
the discussion progresses, including distinctions worth naming.

When changes are ready, present them separately in the
[review format](#review-proposed-changes). Wait for approval and record the
approved changes before asking further design questions.

## Keep the spec current

Before acting on prototype or
implementation feedback, check the relevant glossary entries and behavior rules.
Surface proposed spec changes in the same turn: is “Surprises” a canonical
rename or just a screen label? Call out behavior changes separately. Leave
styling, copy, and prototype shortcuts out unless they change the contract.

You can try an unsettled change in a prototype, but flag the mismatch and
resolve it before implementing the affected behavior for real.

## Refine the model

- **Clarify terminology**

  Flag conflicts with the glossary immediately and propose precise terms when
  language is vague or overloaded. For example: “The glossary distinguishes
  Customer from User. Which do you mean by ‘account’?”

- **Discuss concrete scenarios**

  When domain relationships are being discussed, stress-test them with specific
  scenarios. Invent edge cases that force the user to be precise about the
  boundaries between concepts. For example: "Can part of an order line's quantity
  be cancelled? If so, is cancellation a state of the line, or do we need a
  distinct Cancellation concept?"

- **Cross-reference with code**

  When the user states how something works, check whether the code agrees. Surface
  contradictions: "Your code cancels entire Orders, but you just said partial
  cancellation is possible. Which is right?" Resolve the intended contract with
  the user; current behavior is evidence, not automatically the authority.

- **Propose, then record**

  Don't infer approval from usage. Agree on the name and meaning before adding
  or revising a glossary entry. Don't prefill the glossary from a repo scan.

  Show the exact proposed changes for approval, individually or as a batch.
  Record only what the user approves, and do so promptly. Don't add defaults,
  edge cases, or guarantees. Keep proposals and open questions in chat.

- **Apply approved renames throughout the spec**

  An approved canonical rename applies throughout the spec. Search for the old
  term and update every reference to that concept except intentional `_Avoid_`
  entries; ask separately only if meaning or behavior changes.

## Review proposed changes

Prefer inline HTML. If no HTML renderer is loaded, search your tools for one.
If available, fill in [the HTML template](assets/review.html) and call the
renderer. Otherwise, fill in the [Markdown template](assets/review.md).
Group changes by spec file, omit empty sections, and number decisions across
files so the user can approve them by number. Label each decision with the actual
glossary term or capability heading when changing one, or a short review-only
label for an individual behavior rule. Don't write review labels into the spec.

Choose a diff layout for each decision:

- **Whole addition or deletion:** Show the full entry once, on `+` or `−` rows.
- **Small wording change:** Use an inline word diff. Show shared text once and
  mark only the removed and added spans.
- **Substantial rewrite:** Stack the old `−` rows above the new `+` rows so each
  version can be read on its own. Highlight only the changed spans within the
  rows when supported. Use stacked rows whenever the inline version makes
  either version hard to read.

Add **Why** only to an existing behavior edit that needs a sentence of context.
Put it below the diff, outside the proposed wording. Put requirements in the
proposed rule or example.

## Write the spec

Use `spec/` at the package root in a multi-package monorepo, or the repository
root otherwise. Read any existing spec before proposing changes. Create each
file only when there's an approved change to record.

### Glossary

In `spec/glossary.md`, define context-specific concepts in one or two sentences.
Choose one canonical name and list competing names under `_Avoid_`.

Entries should capture the agreed **domain schema**: the attributes and
relationships that define a concept, including which are required or optional
when that's been decided. Use domain terms, not database or language types.
Put rules about what users can do and how the app responds in Behavior.

```markdown
# Glossary

**Event**: A gift-giving occasion with a required name and date, an optional
description, and a guest list that distinguishes invited guests from those
who've accepted.
_Avoid_: Gathering
```

### Behavior

In `spec/behavior.md`, give each capability a heading named for a caller goal,
not an implementation component. Order capabilities from the simplest useful
behavior to richer cases and interactions as prerequisites allow.

Give each independent rule its own bold bullet, with supporting examples
indented beneath it. Start with a simple example, then boundaries. Keep
rejections beside the rules they enforce.

```markdown
# Behavior

## Place an order

- **Placing an order requires at least one order line.**

  Placing an order with no lines fails with an empty-order error.
```

### Scope

In `spec/scope.md`, record each decision to defer or stub something for now.
Behavior describes the contract you intend to keep. Scope describes where the
current build deliberately falls short of it. A restriction you never expect to
lift is a behavior rule, not a limit.

Give each limit its own bold bullet. Give caller-visible limits an example, as
you would a rule. Internal stubs need none. When a clear condition lifts the
limit, end with an `_Until:_` line naming it. Otherwise, leave it out.

```markdown
# Scope

- **Only card payments are supported.**

  Placing an order paid by invoice fails with an unsupported-payment-method
  error.

  _Until:_ invoicing is available.

- **Tax calculation is stubbed.**

  Every order is taxed at 0%.

  _Until:_ the tax service is integrated.
```

When a limit lifts, remove its entry and propose the behavior rules that replace
it.

## Implementation

When implementing against a spec, read [Implement the spec](references/implement.md)
for how the glossary maps to domain types and schemas and behavior and scope map
to tests.
