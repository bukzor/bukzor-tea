# The TypeScript binding of `/spec/`

One file per section of [the spec][spec], read beside it:

| Spec section          | File                                      |
| --------------------- | ----------------------------------------- |
| Data                  | `src/data.ts`                             |
| A program             | `src/program.ts`                          |
| The loop              | `src/loop.ts`                             |
| The pump              | `src/pump.ts`                             |
| Replaying a trace     | `src/replay.ts`                           |
| the two examples      | `src/canvas.ts`, `src/ask.ts`             |

    pnpm install
    pnpm check     # tsc --noEmit, strict
    pnpm test      # replays every trace; runs the pump with fakes
    pnpm replay    # the harness alone: node src/replay.ts ../spec/*/traces/*.jsonl

[spec]: ../spec/README.md
