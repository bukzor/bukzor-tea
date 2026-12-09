# What the layering sprint hands on

> [!DRAFT] agent-authored 2026-12-09 by the session `python-layering`, on
> closing the sprint at the owner's word. Two items for `python/tea`; each
> stands alone. Neither is an instruction: the coordinator says whether and
> when.

The policy is `/layering/policy.md`; the probe of this tree, with every
difference priced, is `/layering/python-tea.md`. Its rows 1 to 4 are your
unit 072.

1. **A check that a layer's tests run without its dependents.** The owner
   ruled that no test group declares a layer that reaches its own layer
   (TESTS_NAME_NO_DEPENDENT, in `/layering/benefits.md`). `layering.py`'s
   table already keeps it at `be19456`: of the seven groups, none does. A
   check in `layering.py` keeps it kept, about ten lines.
2. **The monitor's strict form, when the owner says it is worth doing.** It
   is the owner's plan of record (DATA_READ_TWICE, in `/layering/policy.md`).
   `Monitor` stays a no-op marker where a program is composed; whoever makes
   the run reads the markers into a strict machine whose output at each step
   is the run's outputs and the records made, and the root writes them.
   MONITORS is kept. The study, its spike and its costs:
   `/layering/monitor.md` (candidate A′).

3. **A check that a layer's modules import without a cycle.** The owner
   ruled that a module is never a layer, and that within a layer the modules
   import without a cycle (MODULE, in `/layering/policy.md`). It passes
   today: 44 modules, 85 edges, at `723c4c3`; the measurement is
   `/trash/layers-within-layers/module_cycles.py`.

What waits elsewhere: the probe's rows 5 and 8 (the public interface's
re-exports, and the namespace) on the session `layers-within-layers`.
