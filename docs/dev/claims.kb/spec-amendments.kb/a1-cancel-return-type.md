---
label: A1_CANCEL_TYPE
standing: agent
why:
  - ../findings.kb/python-cancel-return-type.md
  - ../python-implementation.md
---

# A.1's `Cancel` should not constrain what a cancel function returns

In Python, the `Cancel` type has to return `object`, so that a native cancel
function such as `asyncio.Task.cancel`, which returns `bool`, fits without a
wrapper.

> [!DRAFT] agent-authored 2026-11-27, vetoable

Addendum A.1 now reads:

> ```ts
> export type Cancel = () => void;
> ```

In TypeScript that type already accepts a function that returns a value, so
the sentence is not wrong there. In Python the same signature, written
`Callable[[], None]`, makes pyright reject `task.cancel` ([finding][f]).
The spike's README also suggests `unknown` for TypeScript; nothing it ran
needed that, so it is offered, not proposed.

Proposed text, added after the A.1 code block:

> A cancel function's return value is ignored, so a native cancel such as
> `asyncio.Task.cancel` fits as is. In Python, `Cancel` is
> `Callable[[], object]`.

This holds whatever the answer to [command cancellation][cc]: a source
returns a `Cancel` under both candidates.

[f]: ../findings.kb/python-cancel-return-type.md
[cc]: ../decisions.kb/command-cancellation.md
