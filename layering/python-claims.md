# The layering policy lowered into Python, as claims

> [!DRAFT] agent-authored 2026-12-08 by the session `python-layering`, in the
> notation of `Skill(llm-claims)`, as [the policy's claims][policy] use it. A
> label not stated here (REQUESTS, NAMESPACE, BUILD_FAILS) is stated there.

Much of this is a proof of existence: that Python, with no change to the
language, can hold a layer to the policy. The findings and their probes are
[holding a layer to the policy][strict] and [withholding builtins][builtins].

* PYTHON+ <- NEUTRAL: the lowering into Python -- ontology: distribution, module, submodule, stub, strict, wrapper, runtime package, typing package, gate
  * PARKED!: the Python `bkz.strict.stdlib` is parked outside the layering sprint; `bkz.strict` itself, the policy apart from any language, goes on, to feed live needs
  * DIST+ <- DECLARED_ONCE RUNTIME_CAN TYPING_CAN: a layer is a distribution (the `pip install` sense): its dependency list is the one existing form in which a layer's edges are declared, and both RUNTIME_CAN and TYPING_CAN take such a declaration as their input. Any other grain needs a new format to declare edges in
    * LAYER_COST? <- CHEAP DIST: what a layer costs in Python, and whether a distribution can meet CHEAP: before any code it needs a `pyproject.toml` and a directory, where a dependency group needs a line
    * DEPS <- DIST: a layer's declared dependencies are its edges; only direct ones count, so access through a declared layer to what it declares is not implied
    * TEST_DEPS <- DIST TEST_LAYER: a layer's test layer is a dependency group of its distribution: its edges are that group's entries, not the distribution's dependencies
    * REIFY_PY <- REIFY TYPING_CAN: what bears on REIFY in Python: a dependency group declares a test or test-support layer, and a distribution of its own reifies it fully. A stub or an execution environment covers a directory, so a test that sits beside what it tests is declared apart but can't be checked apart; in a directory of its own it can
    * NEST_LOWER+ <- DIST NESTING: a nested layer is a distribution under its parent's namespace, and a lint holds that only the parent depends on it, since distributions don't nest
  * STDLIB! <- PLATFORM: tentatively, effectful standard-library parts are layers named `stdlib.*`, which conforming layers must use
    * POOL! <- TOGETHER: one distribution holding every adapter is rejected: amending one module's details would pass through it
    * PAIR <- POOL NAMESPACE: an effectful standard-library module X is `bkz.strict.stdlib.X`, holding its requests, and `bkz.world.stdlib.X`, performing them; amending X touches those two and nothing else
    * SINGLETON <- PAIR: a standard-library module with no requests has no `bkz.world` side
    * PURE_EACH+ <- POOL: each pure standard-library module is its own distribution; the prelude holds only what every layer wants (`typing`, `dataclasses`, `enum`, `collections.abc`)
    * NO_STDLIB <- ONLY_LAYERS STDLIB: no layer imports a standard-library module directly
    * WRAPPER+ <- STRICTIFY STDLIB POOL: `bkz.strict.stdlib.X` is the strict layer that holds the standard-library module X: strict, with the one exception that it may import X. Anything else it gets from the other wrappers, as declared dependencies. So for the standard library it takes STRICTIFY_ONE as a rule, which keeps the gate's size linear
      * UNWRAPPED!: the modules that can't be wrapped by going through others stay unrestricted at version zero, and are to be driven to zero over time
  * NAME_SAYS <- NAMESPACE BUILD_FAILS: a module's dotted name says whether it is strict, which is what the runtime package keys on
  * RUNTIME_CAN: a package can make each violation fail at run time for modules in the namespace only: an undeclared layer, a standard-library or third-party import, an effectful builtin -- certified([`python-strict.d/check.sh`][strict-check], Python 3.13.14)
    * RUNTIME_OPTIONAL <- RUNTIME_CAN: the runtime package only withholds, so a program that passes with it behaves the same without it, and may be deployed without it
  * TYPING_CAN: basedpyright alone, in one run, reports an undeclared layer, a standard-library import and an effectful builtin per layer, while a withheld module's types still reach a strict layer through its wrapper -- certified([`python-strict.d/check.sh`][strict-check], basedpyright 1.40.2)
    * TYPING_PACKAGE+ <- TYPING_CAN DIST: a typing-helpers package generates the checker's config and its gated typeshed from the layers' declared dependencies, so the edges are written once
    * TYPING_GAPS?: what the type checker still misses ([the findings][strict], "Gaps"): a third-party import, unless the checker is given a bare interpreter; a plain report for a withheld module written in Python; a wrapper's own `sys.platform` tests
  * BUILTINS_CAN: the effectful builtins can be withheld per distribution for the type checker, per module at run time, and both from one definition -- certified([`python-builtins.d/check.sh`][builtins-check], Python 3.13.14, basedpyright 1.40.2)
    * BUILTINS+ <- BUILTINS_CAN ONLY_LAYERS: a layer's `__builtins__.pyi` star-imports the prelude's replacements, so calling an effectful builtin is a type error in that layer alone; a check holds that each layer has that one stub
    * BUILTINS_RUNTIME <- BUILTINS_CAN BUILD_FAILS: the runtime package withholds the effectful builtins too

[policy]: policy.md
[strict]: python-strict.md
[builtins]: python-builtins.md
[strict-check]: python-strict.d/check.sh
[builtins-check]: python-builtins.d/check.sh
