# Holding a Python layer to the policy, at run time and in the type checker

> [!DRAFT] agent-authored 2026-12-08 by the session `python-layering`, from
> probes made with the owner. Findings: what can be done, and how. What the
> policy takes from them is in [the Python lowering's claims][claims]. The
> owner, of the whole: "that sounds workable."

The owner's ideals for any host's lowering ([!@bukzor] 2026-12-08, sensatim;
[the policy][policy], LOWERING), as they read for Python:

1. A violation fails quickly at run time.
2. Every such failure, and potentially more, is presented by type checking.
3. Liked, not strictly required: no linter beyond the type checker.

All three can be met. Every result below is rerun by
[`python-strict.d/check.sh`][check], on Python 3.13.14 and basedpyright 1.40.2
(pyright 1.1.414). The fixtures are a strict layer `c` that declares only `a`,
which declares the binding of `time`; a second binding, of `os`; and an
unrestricted root. The fixtures call a binding a wrapper and name it
`bkz.strict.stdlib.X`, where [the policy][policy] has `bkz.bindings.X`
(BINDINGS_NAME); the mechanisms key on a prefix either way.

| Violation in a strict layer | Run time, with the runtime package | basedpyright alone |
| --- | --- | --- |
| Imports a layer it doesn't declare, though one it declares does | `ImportError: bkz.strict.c does not declare bkz.strict.stdlib.time` | `Import "bkz.strict.stdlib.time" could not be resolved` |
| Imports a standard-library module | `ImportError: ... may import only bkz.strict.*, not 'time'` | `Import "time" could not be resolved` |
| Calls an effectful builtin | `PermissionError: builtin 'print' is withheld` | an error, by [a builtins stub][builtins] |
| Imports a third-party module | `ImportError: ... may import only bkz.strict.*, not 'pytest'` | `Import "pytest" could not be resolved`, given a bare interpreter: see the gaps |

Without the runtime package, each of them runs silently.

## Run time

[`runtime/bkzstrict_runtime.py`][runtime] is about sixty lines. An import
hook, for modules named `bkz.strict.*` only, runs each with a reduced
`__builtins__`: the effectful builtins raise, and `__import__` checks each
import against the layers the importer declares. Nothing outside the namespace
is touched.

- Being strict is decided by a module's name, so the hook needs no marker
  file.
- It only withholds. A program that passes with it behaves the same without
  it, unless it catches the errors raised; so it can be left out of a
  deployment.
- A wrapper, `bkz.strict.stdlib.X`, keeps `__import__` unreduced.

Untested: the declared edges are a dict in the probe, standing in for each
distribution's metadata; and installing the hook from a `.pth` file.

## The type checker

[`configure.py`][configure] writes a pyright config and a gated copy of
typeshed from one map: each layer's source root, the layers it declares, and
for a wrapper the standard-library module it may import. One run then reports
the violations above.

**Declared layers only.** Each layer is an execution environment whose
`extraPaths` are the source roots of the layers it declares. An undeclared
layer does not resolve. Only direct dependencies are listed, so access through
a declared layer to what it declares is not implied.

**The standard library, withheld per importer.** Pyright resolves an import on
behalf of the file that contains it, with that file's execution environment.
Before it uses a typeshed stub, it asks whether the module exists for that
environment's Python version and platform, by typeshed's `stdlib/VERSIONS`
(`_isStdlibTypeshedStubValidForVersion`, called with `execEnv.pythonVersion`
and `execEnv.pythonPlatform`). That file's syntax, as pyright extends it,
limits a module to named platforms:

```
time: 3.0-;platforms=Linux,Darwin,Windows,bkzstrict-stdlib-time
os: 3.0-;platforms=Linux,Darwin,Windows,bkzstrict-stdlib-os
```

Strict layers are given the made-up platform `bkzstrict`, and each wrapper one
of its own. So `time` exists for the wrapper of `time` and for unrestricted
code, and for nobody else.

**A withheld module's types still reach a strict layer.** Resolution decides
only which file an `import` statement points to. The wrapper imports `time`,
so `time.pyi` is loaded, and the wrapper's signature
(`-> time.struct_time`) is evaluated in the wrapper's file. A strict layer
that calls the wrapper reads that signature and never imports `time` itself:
`struct(t).tm_year` is an `int` there.

**A wrapper is strict but for its one module.** With that rule each line of
`VERSIONS` gains one name, however many wrappers there are. A wrapper gets
anything else through the other wrappers, as a declared dependency. Modules
that can't be wrapped by going through others (`builtins`, `typing`, and what
the checker itself leans on) stay unrestricted for now; the owner means to
drive that list to zero over time.

### What did not work

- An empty `time.pyi` in the layer's source root, beside the importing module,
  or on its `extraPaths`: typeshed's standard library outranks all three.
- An empty `time.pyi` on `stubPath`: it outranks typeshed, for every file in
  the run. The wrapper loses `time` too, and its types reach strict layers as
  `Unknown`.
- Naming, on each module's line, every platform to exclude
  (`platforms=!bkzstrict,!bkzstrict-stdlib-os`): it works, and grows with the
  square of the number of wrappers.
- Gating by `pythonVersion` in place of platform (`time: 3.0-3.13`, strict
  layers checked as 3.14): it works, and checks the two sides as different
  Python versions.

### Gaps

- **A third-party import is reported only when the checker is pointed at an
  interpreter with nothing installed** (`--pythonpath`). Otherwise it finds
  whatever its own environment holds, and says nothing.
- **A withheld module written in Python is reported less plainly.** With its
  stub gated, pyright falls back to the interpreter's own source: `os` gives
  `Stub file not found for "os"`, an error under "all", and its contents stay
  usable with inferred types. `time`, being compiled, is simply unresolved.
- **Unrestricted code needs `"pythonPlatform": "Linux"` set once, at the top
  of the config.** Left unset, it loses the gated modules too; why is not
  found.
- **A wrapper is checked under a made-up platform**, so its own tests of
  `sys.platform` evaluate against that name. A wrapper of `os` is the kind
  that wants real ones.
- **The gated typeshed is a copy**, with one file changed, regenerated on each
  release of the checker. Nobody intended this use of the gate.

Untested: plain pyright (the probe's config is basedpyright's, and one try
with it was inconclusive); gating `dataclasses` and checking that a re-exported
`@dataclass` keeps its behaviour; whether typeshed's own stubs, which import
one another, are affected.

[claims]: python-claims.md
[policy]: policy.md
[check]: python-strict.d/check.sh
[builtins]: python-builtins.md
[runtime]: python-strict.d/runtime/bkzstrict_runtime.py
[configure]: python-strict.d/configure.py
