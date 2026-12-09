# Withholding builtins from a Python layer

> [!DRAFT] agent-authored 2026-12-08 by the session `python-layering`, at the
> owner's request for an examination, "just for proof of existence". Findings,
> not policy: which mechanism the policy uses, if any, is unruled
> ([the claims][claims], BUILTINS and BUILTINS_RUNTIME). The same done for
> imports, per layer: [holding a layer to the policy][strict].

A layer performs no effect, yet `open`, `print`, `input`, `eval`, `exec`,
`breakpoint` and `compile` need no import, so declaring dependencies doesn't
withhold them. Each mechanism below does. Every result is rerun by
[`python-builtins.d/check.sh`][check]; it was run on Python 3.13.14 and
basedpyright 1.40.2 (pyright 1.1.414).

## At run time

| Mechanism | Grain | Result |
| --- | --- | --- |
| A `.pth` file: `import builtins; builtins.open = None` (the owner's) | the process | `open(...)` raises `TypeError`. So do `shutil.copyfile` and `tokenize.open`, which call the builtin; `io.open` and `pathlib` still work. |
| An import hook that runs a layer's modules with a reduced `__builtins__` ([`runtime-hook/`][hook]) | the module | The layer's `open`, `print` and `eval` raise, inside a lambda and a method too. A root layer and the main script in the same process keep theirs. |

The hook is a meta-path finder that wraps the loader and sets
`module.__dict__["__builtins__"]` before the module runs. Its limits:

- It rests on a CPython detail: a function takes its builtins from its
  module's globals.
- `import builtins; builtins.open(...)` inside the layer escapes it. A rule
  that a strict layer imports only strict layers and bindings (ONLY_LAYERS,
  MAY_NAME) already bans that import.

## For pyright and basedpyright

| Mechanism | Grain | Result |
| --- | --- | --- |
| A `__builtins__.pyi` stub ([`per-distribution/`][dist], [`nesting/`][nest]) | a directory and what is below it | With `open: None` in it, a call is `Object of type "None" cannot be called`. |
| A filtered copy of typeshed, by `typeshedPath` ([`filtered-typeshed/`][typeshed]) | the config | `"open" is not defined`. An execution environment can't set `typeshedPath`, so each distribution would need its own config and run. |

Pyright documents the stub for adding names; it also overrides them. What the
probes show of it:

- **Per distribution.** A stub at one distribution's source root leaves the
  distribution beside it untouched, under one config.
- **Per portion of a namespace.** `bkz.bindings.time` in one distribution is
  withheld while `bkz.world.time` in another is not.
- **Per subpackage.** A stub in a subdirectory covers that directory and those
  below it, with no execution environment declared for it.
- **The nearest stub replaces any above it; they don't merge.** A subpackage
  whose stub restores only `print` gets `open` back too, and an empty stub
  restores everything. So an empty file lifts the restriction: a check must
  hold that a layer has one stub, at its source root, with the expected
  content.
- **Not per file.** Two modules in one directory can't differ.

Untested: whether plain pyright agrees on every row (it agreed on the
one-definition probe), and Python versions other than 3.13.

## Both, from one definition

[`one-definition/`][one]: one real module in the prelude, which the probe
names `bkz.strict.prelude`, defines a replacement for each withheld builtin, a
function marked `@deprecated` that returns `Never` and raises
`PermissionError`. The policy names no home for the prelude, only what it
holds (PRELUDE). The probe's `hook` module sits in it too, and imports the
standard library, which a strict layer may not (NO_STDLIB); the hook belongs
outside the namespace, with the runtime package.

- **Typing:** each layer's `__builtins__.pyi` is one line,
  `from bkz.strict.prelude.withheld import *`.
- **Run time:** the import hook builds its reduced builtins from the same
  module, and treats a package as a layer when it ships that stub.

Under basedpyright's "all", a call in the layer is
`The function "open" is deprecated: builtin 'open' is withheld from layers;
request it instead`, and at run time the same words as a `PermissionError`.
The root layer is untouched by both.

- A call to a `Never`-returning function is no error on its own, even under
  "all"; `reportDeprecated` is what reports it.
- A factory (`open = withheld("open")`) loses the deprecation, so each name
  has its own `def`.
- A placeholder class with no `__call__` also works, without
  `reportDeprecated`, with a worse message.

Untested: installing the hook from a `.pth` that the prelude's distribution
ships (the probe's main script installs it), and the hook's test for "is this
a layer" on subpackages. The two probes disagree on where the stub sits: at
the source root for typing, inside the import package for the hook's test. A
real design picks one marker. The probes' layers (`purelayer`, `strict`) are
top-level packages, not `bkz.strict.X` as the policy names them. The hook's
test reads the top-level package's `__file__`, which a namespace package such
as `bkz` lacks, so it would need rework before it held a layer so named.

[claims]: python-claims.md
[strict]: python-strict.md
[check]: python-builtins.d/check.sh
[hook]: python-builtins.d/runtime-hook/
[dist]: python-builtins.d/per-distribution/
[nest]: python-builtins.d/nesting/
[typeshed]: python-builtins.d/filtered-typeshed/
[one]: python-builtins.d/one-definition/
