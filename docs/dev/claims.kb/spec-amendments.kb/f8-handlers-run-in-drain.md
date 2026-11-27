---
label: F8_HANDLERS_IN_DRAIN
standing: agent
why:
  - ../findings.kb/draw-in-render-count.md
---

# F8 orders messages but not when a command reaches its handler

F8 should say that commands are handed to handlers in emission order
before the drain returns.

> [!DRAFT] agent-authored 2026-11-27, vetoable

F8 now reads, in part:

> Messages are processed one at a time, in dispatch order, with no
> re-entrancy. Subscriptions are reconciled, and `render` is called, only
> once the queue is empty.

It says nothing about when a command emitted by `update` reaches its
handler. For per-frame output that matters: a draw emitted from the frame
message must run before the animation-frame callback returns, or at least
before the next macrotask, or it lands a frame late. The GPU spike's core
ran handlers synchronously in the drain and its draw-per-frame test
depends on that ([finding][f]); the guarantee was argued from that
design, and no spike tested a core that delays handlers.

Proposed addition to F8, after its second sentence:

> Commands are handed to handlers in emission order before the drain
> returns.

This leaves F8's last sentence, on render timing, to
[the draw-placement decision][d], which may rewrite it.

[f]: ../findings.kb/draw-in-render-count.md
[d]: ../decisions.kb/draw-placement.md
