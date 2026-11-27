---
label: CORE_LINE_COUNTS
standing: bare
verify: >-
  p() { pnpm dlx prettier@3.10.1 --stdin-filepath x.ts < "$1" 2>/dev/null; };
  c() { grep -v '^\s*$' | grep -vc '^\s*\(//\|\*\|/\*\)'; };
  [ "$(p spikes/runtime-loop/run.ts | wc -l)" = 153 ] &&
  [ "$(p spikes/runtime-loop/run.ts | c)" = 133 ] &&
  [ "$(p spikes/elm-style-types/src/tea.ts | wc -l)" = 259 ] &&
  [ "$(p spikes/elm-style-types/src/tea.ts | c)" = 224 ] &&
  [ "$(p spikes/constructor-tags/src/tea.ts | wc -l)" = 242 ] &&
  [ "$(p spikes/constructor-tags/src/tea.ts | c)" = 188 ] &&
  [ "$(cd spikes/python-loop && uv run ruff format --stdin-filename x.py < tea.py | wc -l)" = 227 ] &&
  [ "$(cd spikes/python-loop && uv run ruff format --stdin-filename x.py < tea.py | grep -vc '^\s*$')" = 183 ]
---

# How many lines each core is, counted the same way

Counted the same way, the cores are 153 to 259 lines when every
formatted line counts, and 133 to 224 when blank and comment lines do
not. The spikes' own READMEs quote numbers on different scales, so their
figures cannot be set side by side: the TypeScript loop's 153 counts
every line, while the 224 and the 188 count only non-blank, non-comment
lines.

| Core | Every formatted line | Non-blank, non-comment, formatted |
|---|---|---|
| TypeScript runtime loop alone (`run.ts`), with no public types | 153 | 133 |
| TypeScript Elm-style core: types, `map`, `run`, a test interpreter | 259 | 224 |
| TypeScript constructor-tag core: types and `run` | 242 | 188 |
| Python runtime loop (`tea.py`), typed, with fail-stop and the thread guard | 227 | 183 |

Formatting is Prettier 3.10.1 with its defaults for TypeScript and
`ruff format` for Python. The Python file has 44 blank lines and no
comment lines, and 15 of its 183 non-blank lines are docstrings, which
the TypeScript count would have excluded as comments. How many of the 44
blank lines the formatter added is not measured, so "the Python
formatter costs about 45 lines" is the blank-line count, not a measured
cost.

The four cores are not the same program. The runtime loop has no
routing and few types; the Elm-style and constructor-tag cores add the
types and a `run`; the Python loop adds fail-stop and a thread guard
that no TypeScript core in the table has. No one has measured one
complete core, runtime and types, in one design and one language.
The Python routing types are a further 159 lines in
the python-types spike's `core.py`, which are not in the 227 and may
overlap it.

The spec's budget is "target: 200 lines". Every core in the table is
over 200 counting every formatted line except the bare TypeScript loop.
Counting non-blank, non-comment lines, the constructor-tag core (188)
and the Python loop (183) are under it and the Elm-style core (224) is
over.

Evidence: [runtime loop][rl], [Elm-style layout][es],
[constructor-tag surface][ct], [Python loop][pl].

[rl]: ../../../../spikes/runtime-loop/README.md
[es]: ../../../../spikes/elm-style-types/README.md#layout
[ct]: ../../../../spikes/constructor-tags/README.md#surface
[pl]: ../../../../spikes/python-loop/README.md#q1
