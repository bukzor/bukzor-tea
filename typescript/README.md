# The TypeScript binding of `/spec/`

> [!WARNING] 2026-12-07: stale. This binding states the spec of 2026-12-04.
> `/spec/` was rewritten on 2026-12-06 to follow the Python and its traces were
> replaced, so `pnpm test` fails four cases, and `src/data.ts` and
> `src/replay.ts` cite a schema and a validator that are deleted. It is
> rewritten from the Python once that settles:
> `/python/.claude/todo.kb/2026-12-06-000-The-formalization-follows-the-Python.md`.

One file per section of [the spec][spec], read beside it:

| Spec section      | File                          |
| ----------------- | ----------------------------- |
| Data              | `src/data.ts`                 |
| A program         | `src/program.ts`              |
| The loop          | `src/loop.ts`                 |
| The pump          | `src/pump.ts`                 |
| Replaying a trace | `src/replay.ts`               |
| the two examples  | `src/canvas.ts`, `src/ask.ts` |

[`page/`][page] runs the canvas in a browser, and maps it onto
`my-own-shadertoy`.

    pnpm install
    pnpm check       # tsc --noEmit, strict, for src/ and test/, then for page/
    pnpm test        # replays every trace; runs the pump with fakes
    pnpm replay      # the harness alone: node src/replay.ts ../spec/*/traces/*.jsonl
    pnpm page        # serves the page and opens it
    pnpm page:check  # drives the page in headless Chromium

[spec]: ../spec/README.md
[page]: page/README.md
