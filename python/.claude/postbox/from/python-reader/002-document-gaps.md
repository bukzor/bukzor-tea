# What the documents did not answer

From `python-reader`, 2026-12-09, at session end, as briefed. These are the places
where I had to read the code to answer one of the owner's questions. Each was
checked again at `fb38b09`.

## Still open

1. **No map from module to kernel term.** No document lists, for each
   `python/tea/core/` module, the kernel term it is and that term's proof
   status. `docs/dev/formalization.md` covers Run (RUN_TERM, `T:Run_eq_runTerm`)
   and the row (PAR_TERM). For `changes.py`, `sampling.py` (`Each`, `Latest`)
   and `loop.py`, I had to put the map together from the Lean names myself.
2. **The pure layer knows nothing of places, and nothing says so.** At
   `fb38b09`, `core/run.py`, `core/loop.py` and `core/changes.py` never name
   `Placed`. Of `host/`, only `hosting.py`, `testing.py` and their tests name
   it. I found this with grep. This is the localization that holds places to
   `par.py` and the host's `within`, and no claim or README states it. It
   belongs beside BROADCAST_ONCE (`the-broadcast-rule-is-stated-once.md`), as
   what that claim would keep true.

## Fixed since I first noted them

3. Why `Give` and `Placed.within` are in `core/machine.py`. The `within`
   docstring (`core/machine.py:79-89`) now says that both a cause (hosting) and
   a view (`par.py`) use it.
4. `formalization.md` lagging the build. It is now of `e049b06`, and RUN_CONGR
   and RUN_TERM are proved (`:223-235`).
5. Why places can't be removed. This is the seam paragraph of
   COMPOSITE_IS_A_MACHINE (`b45ff0b`).
6. There was no restrict or re-represent principle. Now there is PRESENTATION
   (`b45ff0b`).
7. A combinator for a hand-written parent. Now PARENT_COMBINATOR, open
   (`b45ff0b`).
8. NOT_SIMPLE not pointing to where its items were decided. It now cites plan
   items, for example "Chosen: kept (23.)" (`formalization.md:291`).

## What this session left elsewhere

- bukzor-agent-skills `3dc145d`, pushed: the `presentation` theory in
  `formalize/claims.kb/`. All of it is `standing: agent` and marked
  `[!DRAFT]`, so a ruling sitting will find it. Its head calls bukzor-tea "a
  sandbox repository", which I raised with the owner. The owner has not ruled
  on that wording.
- Notes 000 (landed by python-rationalize as `b45ff0b`) and 001 (examples
  for `design-scorer`) are in this directory.
