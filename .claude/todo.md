---
managed-by: Skill(llm-subtask)
status: open
---

Work here is briefed by the coordinator (`docs/dev/subagent-handoffs.kb/`). This
list says what is owed; the detail is at each site it points to.

- [ ] Burn down the owner's TODOs of 2026-12-04. Each is a `[!TODO]` callout in
      the spec or a `# TODO` comment in the Python, and says what is wanted:
      `git grep -n -e '\[!TODO\]' -e '# TODO' -- spec python`
    - [ ] The canvas everywhere follows `python/canvas.py`: the canvas page of
          the spec, its hand-written trace, the Lean program (which regenerates
          the other four traces), the TypeScript program and its page. Until
          then seven tests in `python/replay_test.py` fail.
    - [ ] Every source of messages is named by an output of the program; what
          `"frames"`, `"keydown"` and a tick ask for; parameters.
    - [ ] `init` takes the level-input.
    - [ ] A route is the name of a kind of message; a checked type per kind.
    - [ ] In the Python: `Program` as an interface a frozen dataclass
          implements, each part's functions grouped the same way, and a typing
          pass over bare `str` and `dict`.
    - [ ] Wording: `None` is a sample, not an arrival; whole numbers bind traces
          and conformance only.
- [ ] Build counter-plus-HTTP, with the size comparison against Elm's
      (TEA_ALT_PROOF). The owner asked for it beside the canvas.
- [ ] The owner's review of the spec, `docs/dev/unruled.kb/01-read-the-spec.md`,
      has the pump and the trace format still to walk.

## Later

We haven't (yet) decided where to place these in the task queue.
Please read and consider slotting them.

- What stands between the built slice and a generalized MVC: the open claims
  listed in `docs/dev/unruled.kb/01-read-the-spec.md`.
