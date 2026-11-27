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
  [ "$(cd spikes/python-loop && uv run ruff format --stdin-filename x.py < tea.py | grep -vc '^\s*$')" = 183 ] &&
  [ "$(p spikes/integrated-typescript/src/tea.ts | wc -l)" = 266 ] &&
  [ "$(p spikes/integrated-typescript/src/tea.ts | c)" = 213 ] &&
  [ "$(p spikes/integrated-typescript/src/declared.ts | wc -l)" = 171 ] &&
  [ "$(p spikes/integrated-typescript/src/declared.ts | c)" = 145 ] &&
  [ "$(cd spikes/integrated-python && uv run ruff format --stdin-filename x.py < tea.py | wc -l)" = 313 ] &&
  [ "$(cd spikes/integrated-python && uv run ruff format --stdin-filename x.py < tea.py | grep -v '^\s*$' | grep -vc '^\s*#')" = 239 ] &&
  [ "$(cd spikes/integrated-python && uv run ruff format --stdin-filename x.py < declared.py | wc -l)" = 151 ] &&
  [ "$(cd spikes/integrated-python && uv run ruff format --stdin-filename x.py < declared.py | grep -v '^\s*$' | grep -vc '^\s*#')" = 120 ] &&
  d() { python3 -I -c 'import ast,sys; s=sys.stdin.read(); k=set(); [k.update(range(b[0].lineno,b[0].end_lineno+1)) for n in ast.walk(ast.parse(s)) if isinstance(n,(ast.Module,ast.ClassDef,ast.FunctionDef,ast.AsyncFunctionDef)) for b in [n.body] if b and isinstance(b[0],ast.Expr) and isinstance(b[0].value,ast.Constant) and isinstance(b[0].value.value,str)]; print(sum(1 for i,l in enumerate(s.splitlines(),1) if l.strip() and not l.lstrip().startswith("#") and i not in k))'; } &&
  [ "$(cd spikes/integrated-python && uv run ruff format --stdin-filename x.py < tea.py | d)" = 215 ]
---

# How many lines each core is, counted the same way

Counted the same way, the cores are 153 to 313 lines when every
formatted line counts, and 133 to 239 when blank and comment lines do
not. The two complete cores, each taking every front-runner at once, are
over 200 under both rules, and they are the same size to within two lines
once Python's docstrings are counted as the comments they are. The spikes'
own READMEs quote numbers on different scales, so their figures cannot be
set side by side: the TypeScript loop's 153 counts every line, while the
224 and the 188 count only non-blank, non-comment lines.

| Core | Every formatted line | Non-blank, non-comment, formatted |
|---|---|---|
| TypeScript runtime loop alone (`run.ts`), with no public types | 153 | 133 |
| TypeScript Elm-style core: types, `map`, `run`, a test interpreter | 259 | 224 |
| TypeScript constructor-tag core: types and `run` | 242 | 188 |
| Python runtime loop (`tea.py`), typed, with fail-stop and the thread guard | 227 | 183 |
| TypeScript complete core: every front-runner, fail-stop, types and `run` | 266 | 213 |
| Python complete core: every front-runner, typed | 313 | 239 |
| TypeScript declared-children combinator, beside its core | 171 | 145 |
| Python declared-children combinator, beside its core | 151 | 120 |

Formatting is Prettier 3.10.1 with its defaults for TypeScript and
`ruff format` for Python. The complete TypeScript core is 25
non-blank lines longer than the constructor-tag core. The spike's own
account of where they went, not certified by the check, is 19 in the
runtime (fail-stop, the handle's `failure`, a per-source `on` flag,
`render` inside the drain loop, and the check that a cancel is a
function) and 6 in the types (the leaf phantom, and `NoInfer`).

Python's complete core has 24 docstring lines among its 239, which the
TypeScript count would have excluded as comments. Without them it is 215,
against TypeScript's 213. Python's 313 formatted lines are 18 percent
over TypeScript's 266, its 239 non-blank lines 12 percent over 213, and
its 215 non-docstring lines under 1 percent over. The 74 blank lines are
what the formatter's layout adds.

The first four cores are not the same program. The runtime loop has no
routing and few types; the Elm-style and constructor-tag cores add the
types and a `run`; the Python loop adds fail-stop and a thread guard that
no TypeScript core among them has. The two complete cores are like for
like: one design, runtime and types together, every front-runner. The
python-types spike's routing types are a further 159 lines in its
`core.py`, which are not in the 227 and may overlap it.

The spec's budget is "target: 200 lines". Counting every formatted line,
only the bare TypeScript loop is under 200. Counting non-blank,
non-comment lines, the constructor-tag core (188) and the Python loop (183)
are under it, and the Elm-style core (224) and both complete cores (213
and 239) are over.

Evidence: [runtime loop][rl], [Elm-style layout][es],
[constructor-tag surface][ct], [Python loop][pl],
[TypeScript complete core][its], [Python complete core][ipy].

[rl]: ../../../../spikes/runtime-loop/README.md
[es]: ../../../../spikes/elm-style-types/README.md#layout
[ct]: ../../../../spikes/constructor-tags/README.md#surface
[pl]: ../../../../spikes/python-loop/README.md#q1
[its]: ../../../../spikes/integrated-typescript/README.md#answer
[ipy]: ../../../../spikes/integrated-python/README.md#answer
