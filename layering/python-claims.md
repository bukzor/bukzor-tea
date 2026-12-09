# The layering policy lowered into Python, as claims

> [!DRAFT] agent-authored 2026-12-08 by the session `python-layering`, in the
> notation of `Skill(llm-claims)`, as [the policy's claims][policy] use it. A
> label not stated here (REQUESTS, NAMESPACE, BUILD_FAILS) is stated there.

Much of this is a proof of existence: that Python, with no change to the
language, can hold a layer to the policy. The findings and their probes are
[holding a layer to the policy][strict] and [withholding builtins][builtins].

* PYTHON+ <- NEUTRAL: the lowering into Python -- ontology: distribution, module, submodule, stub, strict, runtime package, typing package, gate
  * PARKED!: the bindings of Python's standard library are parked outside the layering sprint; the policy apart from any language goes on, to feed live needs. Parked is mothballed, not frozen: no new building, and its pages and probes are kept in step with the policy at low effort, so that they don't rot past reading
  * DIST?+ <- DECLARED_ONCE RUNTIME_CAN TYPING_CAN: a layer is a distribution (the `pip install` sense): its dependency list is the one existing form in which a layer's edges are declared, and both RUNTIME_CAN and TYPING_CAN take such a declaration as their input. Any other grain needs a new format to declare edges in
    * LAYER_COST? <- CHEAP DIST NEST_LOWER: whether a distribution per outermost layer can meet CHEAP; an inner layer costs a line of its holder's table. Measured in [kids' finance](kids-finance.md): ten were written and checked inside an hour, so it is affordable; and a layer costs about 13 lines of `pyproject.toml` and five directories before its first line of code, 8 of each 12 lines the same everywhere, with no way to share them. That is 121 lines of declaration against 199 of source. A dependency group costs a line
    * DEPS <- DIST SKIP: a layer's declared dependencies are its edges; only direct ones count, so access through a declared layer to what it declares is not implied
    * TEST_DEPS <- DIST TEST_LAYER TEST_INHERITS: a layer's test layer is a dependency group of its distribution, which lists what the tests need beside the distribution's own dependencies; the tests see both. [Kids' finance](kids-finance.md)'s checker gives a layer's tests its layer's edges, so each group there is `pytest` alone
    * REIFY_PY <- REIFY TYPING_CAN: what bears on REIFY in Python: a dependency group declares a test layer, or a layer's testing, and a distribution of its own reifies it fully. A stub or an execution environment covers a directory, so a test that sits beside what it tests is declared apart but can't be checked apart; in a directory of its own it can
    * NEST_LOWER! <- DIST INSIDE: only an outermost layer is a distribution. An inner layer is a declared subpackage of its holder, in the holder's distribution, and costs a line of its table; a lint holds INSIDE, since a distribution hides nothing of its subpackages
  * STDLIB?! <- PLATFORM BINDINGS: tentatively, the standard library is a foreign system like any other: its effectful modules are reached through their bindings, which conforming layers must use
    * POOL! <- TOGETHER: one distribution holding every binding is rejected: amending one module's details would pass through it
    * PAIR <- POOL BINDINGS_NAME BINDING_REQUESTS: an effectful module X is `bkz.bindings.X`, holding its requests, and `bkz.world.X`, performing them; amending X touches those two and nothing else. X is the name Python imports by, which for a third-party library is its module's and may differ from its distribution's (`yaml`, from `PyYAML`)
    * SINGLETON <- PAIR: a module with no requests has no `bkz.world` side
    * PURE_EACH+ <- POOL DIST STRICTIFY_ONE PRELUDE: each pure standard-library module's binding is its own distribution; the prelude holds only what every layer wants (`typing`, `dataclasses`, `enum`, `collections.abc`)
    * NO_STDLIB <- ONLY_LAYERS STDLIB: no strict layer imports a standard-library module directly
    * BINDING_IMPORTS <- MAY_NAME STRICTIFY_ONE: `bkz.bindings.X` is held to every strict rule but one: it may import X. Anything else it gets from other bindings, as declared dependencies. Its name says which import is allowed, and the gate gains one name per binding
      * UNBOUND! <- BINDING_IMPORTS: the modules that can't be bound by going through others stay unrestricted at version zero, and are to be driven to zero over time
  * NAME_SAYS <- NAMESPACE BINDINGS_NAME BUILD_FAILS: a module's dotted name says whether it is strict, a binding (and of what), or neither, which is what the runtime package and the gate key on
  * RUNTIME_CAN: a package can make each violation fail at run time for modules in the namespace only: an undeclared layer, a standard-library or third-party import, an effectful builtin -- certified([`python-strict.d/check.sh`][strict-check], Python 3.13.14)
    * RUNTIME_OPTIONAL <- RUNTIME_CAN: the runtime package only withholds, so a program that passes with it behaves the same without it, and may be deployed without it
  * TYPING_CAN: basedpyright alone, in one run, reports an undeclared layer, a standard-library import and an effectful builtin per layer, while a withheld module's types still reach a strict layer through its binding -- certified([`python-strict.d/check.sh`][strict-check], basedpyright 1.40.2)
    * TYPING_PACKAGE <- TYPING_CAN DIST DECLARED_ONCE: a typing-helpers package generates the checker's config and its gated typeshed from the layers' declared dependencies, so the edges are written once
    * TYPING_GAPS? <- TYPING_CAN: what the type checker still misses ([the findings][strict], "Gaps"): a third-party import, unless the checker is given a bare interpreter; a plain report for a withheld module written in Python; a wrapper's own `sys.platform` tests
  * BUILTINS_CAN: the effectful builtins can be withheld per distribution for the type checker, per module at run time, and both from one definition -- certified([`python-builtins.d/check.sh`][builtins-check], Python 3.13.14, basedpyright 1.40.2)
    * BUILTINS+ <- BUILTINS_CAN ONLY_LAYERS: a layer's `__builtins__.pyi` star-imports the prelude's replacements, so calling an effectful builtin is a type error in that layer alone; a check holds that each layer has that one stub
    * BUILTINS_RUNTIME <- BUILTINS_CAN BUILD_FAILS: the runtime package withholds the effectful builtins too

[policy]: policy.md
[strict]: python-strict.md
[builtins]: python-builtins.md
[strict-check]: python-strict.d/check.sh
[builtins-check]: python-builtins.d/check.sh
