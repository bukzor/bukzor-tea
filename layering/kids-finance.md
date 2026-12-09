# Kids' finance, lowered into Python, with two change events run

> [!DRAFT] agent-authored 2026-12-08 by the session `python-layering` and its
> sub-agents for units 003 and 004: the second case of [the case
> studies][cases] against [the policy][policy], lowered into Python (LOWERED,
> FOREIGN_IN_CASES). Unruled.

Everything measured here is rerun by [`kids-finance.d/check.sh`][check], on
Python 3.13.14 and basedpyright 1.40.2.

**Wrapping never paid.** Two change events to money's Amount were each run
twice from the same start: once with iou and store passing money's Amount on,
once with each giving opaque types of its own. The first changed Amount's
representation, the second its operations. In both, the two variants broke
in the same files and were mended by the same lines; the wrapping had cost
45 lines and five classes before either came, and saved none.

## The first event: a move to Japan

The family moved to Japan: other coins, other bills, and an Amount counted in
yen, which have no minor unit.

**Wrapping contained nothing.** Both variants broke in the same seven files,
with the same 70 checker errors, and were mended by the same 87 changed
lines. The source of iou, store, child and parent was untouched in both.

**What contained the move was how the layers above hold an Amount, not
whose type it was.** They use only its operations: add, subtract, compare,
print (GRADES: public operations on an opaque type from below). The move
reached exactly the code that reads the representation or names a coin:

- money itself;
- the strict bank, which reads `amount.cents` to give the foreign bank its
  minor units. It sits at a foreign edge and is touched however the layers
  above it wrap;
- the root, which names coins to fill a jar;
- the tests, which name coins to make values: 26 of the 43 lines removed.

**A layer that also declares the lower layer can't be shielded from it.** The
child and the parent declare money themselves (SKIP), and need an Amount back
from a note or a purchase: the child adds a claim to its jars, the parent
deposits a note at the bank. So every opaque type needed an exit,
`in_money()`, that gives money's Amount again. With the exit, wrapping is
passing on plus conversions. The benefit CONTAINED ("it stops at any layer
that gives an opaque type of its own") never applies in this case: no
layer above iou or store holds their types without declaring money too.

## The second event: two currencies at once

The family still lives on dollars, and Grandma in Japan sends Sam a
1000-yen bill for his birthday. Dad holds it for him, beside the $20 he
holds already. So an Amount gains a currency, and dollars and yen don't add
up: adding or comparing across currencies fails (`CurrencyMismatch`). money
gains what that needs: a `Currency`, a zero per currency in place of one
`ZERO`, and a `Purse` that holds several currencies, each counted apart.

**Wrapping contained nothing, again.** Both variants broke in the same seven
files, and were mended by the same 144 changed lines, 106 of them in money.
Outside money the repair was one line in the bank (the deposit's currency is
the Amount's), one in iou (its zero is the payment's currency's), two in the
child (its worth is a Purse), the root's new scenario, and the tests'
amounts, which now name their currency. The store, the parent, the binding
and its interpreter were untouched in both.

**The wrappers forwarded the change.** Each wrapper's operations call
Amount's, so a wrapper refuses yen exactly where a passed-on Amount does: iou
refuses a dollar note repaid in yen, and the store yen paid for a dollar
item, in both variants alike. And `in_money()` handed the child Grandma's yen
as money's Amount, so the child's worth broke in both alike. An opaque type
that forwards the lower type's operations contains a change to them no better
than passing the type on.

**The one change that mattered, the checker didn't see.** Its 18 errors (19
with wrapping: the same line reported once more) are all names: an Amount
made without a currency, `ZERO`, `CURRENCY`, `cents`. The child's worth,
which adds its jars and its claims, type-checks unchanged and fails only at
run time, once it holds a claim in yen; no test that existed held two
currencies, so none caught it. The root's new scenario did. This is what an
operations change is: code above that relied on an operation being total
(any two Amounts add) is still well typed, and wrong.

**What would have contained it is interpreting, not wrapping.** A layer that
decided what yen mean on its side (an IOU that converts at the day's rate, a
child who keeps yen in a jar of their own) would have held the change at
that layer. That is INTERPRET's case: a layer hides a lower type where it
relies on an invariant the type doesn't carry. Neither iou nor store relies
on one here.

## The model, as lowered

Each layer is a distribution with its own `pyproject.toml`; its
`dependencies` are its edges (DIST, DEPS), and its `tests` dependency group is
its test layer's (TEST_DEPS). The bank is somebody else's: a stand-in module,
`toybank`, outside the three namespaces, held by a binding whose requests are
opening an account and depositing, performed by an interpreter (BINDINGS,
PAIR, REQUESTS).

```
money                money:                                  Amount (in cents), Coin, Bill
iou                  iou: money                              IOU (debtor, creditor, Amount)
store                store: money                            Item; Price, Payment, Change, aliases of Amount
bindings.toybank     bindings/toybank: toybank               OpenAccount, Deposit (requests); AccountNumber
bank                 bank: money bindings/toybank            Guardian (a capability); requests in money's terms
child                child: money iou store                  Jars; Claim, Debt (a note, interpreted)
parent               parent: money iou bank bindings/toybank holds a child's money; opens and fills an account
world.toybank        world/toybank: toybank bindings/toybank performs the requests on a toybank.Bank
family (the root)    family: toybank money bank child parent world/toybank
```

A test layer sees what its layer declares (TEST_INHERITS) and declares only
what its tests need beside: here nothing, so each `tests` group is `pytest`
alone. The root, `family`, is outside `bkz.*` (STRICT_ONLY). It wires the
child and the parent, mints the guardian's capability and hands it to the
parent, and performs the bank's requests.

The trees, side by side so the diffs rerun: `pass/before` and `wrap/before`,
and from each, one tree per event: `japan`, `two-currencies`.
[`layers.py`][layers] reads the declarations to type-check a tree, run its
tests, and count a diff per layer. [`across-currencies.py`][across] shows
what each layer does at run time with yen where it expects dollars.

## Measured costs

| Measure | Passing on | Wrapping |
| --- | --- | --- |
| Cost before any change | none | +72 −27 lines, in iou, store, child, parent and their tests. Five classes (`iou.Sum`; store's private base, `Price`, `Payment`, `Change`), two constructors (`iou.write`, `store.item`), four conversions back (`in_money()`: three in child, one in parent) |
| Japan: checker errors once money alone has changed | 70, in 7 files: bank, family, and the tests of bank, child, iou, parent, store | the same 70, in the same files |
| Japan: lines the repair changed | −43 +44 | −43 +44, the same lines |
| Japan: source the repair changed | money, bank, family | money, bank, family |
| Japan: source left alone | iou, store, child, parent, the binding, its interpreter, toybank | the same |
| Two currencies: checker errors once money alone has changed | 18, in 7 files: bank, iou, family, and the tests of child, family, iou, store. None in the child's source, which breaks | 19, in the same files: iou's one line reported once more |
| Two currencies: lines the repair changed | −29 +115; money −14 +92 | −29 +115, the same lines |
| Two currencies: source the repair changed | money, bank, iou, child, family | money, bank, iou, child, family |
| Two currencies: source left alone | store, parent, the binding, its interpreter, toybank | the same |
| Two currencies: yen where dollars are expected, at run time | iou, the store and the child refuse it; the child's worth, unrepaired, refuses it too | the same, through the wrappers |
| What a layer costs (pass/before) | 10 distributions. 121 non-blank lines of `pyproject.toml`, 8 of each 12 the same everywhere, and 12 more in the workspace root, one per layer; each module 5 directories deep. Against 199 lines of source and 68 of tests | the same |

In the move to Japan the checker reported every file whose names the move
broke, and the one change it could not see, a value (the root's test expects
¥1110 where it expected $20.35), its test caught. With two currencies the
checker reported every name, and missed the one change in meaning, the
child's worth.

## Each claim it bears on

- **PASS_OR_WRAP, HIDING: against wrapping, for both events.** Wrapping cost
  45 lines and saved none, for a change to Amount's representation and for a
  change to its operations. The wrappers forward Amount's operations, and
  their exits hand the layers above an Amount, so either change goes through
  them unchanged.
- **EXIT: holds.** Every layer that held a wrapper took its exit, and
  `in_money()` carried the yen through to the child.
- **INTERPRET: for.** The one hiding that buys something, the child's Claim
  and Debt from an IOU, guards an invariant (which way the note runs), costs
  one function, and neither event touched it. An Amount needs no
  interpreting, and passed on, it cost nothing. A change to Amount's
  operations is contained only by a layer that interprets it.
- **BETWEEN_VALUES: for.** "Same currency" is an invariant between two
  values, so it is checked at run time, and the checker can't see code that
  breaks it.
- **CONTAINED: holds, and is vacuous here.** It stops a change at a wrapping
  layer only for a layer that holds the wrapper's types without declaring the
  wrapped layer. With SKIP, a layer that wants the lower type declares it,
  and kids' finance has no layer that doesn't.
- **GRADES: for, and it carried the result.** A layer above that uses only an
  opaque type's operations is untouched by a change to its representation.
  Amount's field is public in Python; nothing above money read it but bank.
  A change to the operations themselves reaches every layer that uses them,
  and the checker finds it only where a name changed.
- **ALIAS: for.** The store's aliases cost nothing in either event: an alias
  of Amount moves with Amount.
- **TESTED_WITHOUT_DEPENDENTS, HERMETIC: for.** Each layer's tests ran with only the layers
  it reaches on the path, and with no effect: the parent's tests assert the
  requests it emits, and nothing answers them (TEST_ROOT). `uv sync --package
  bkz-strict-child --group tests` installs the child, money, iou and store, and
  not bank or parent.
- **TEST_DEPS, TEST_EDGE, TEST_INHERITS: for.** A test layer sees what its
  layer sees, plus its group, and loses nothing in this case: no test here
  needed an edge its layer lacked, so every `tests` group is `pytest` alone.
  The checker gives a layer's tests its layer's edges, and the negative check
  still reports a test that names a layer its layer doesn't declare.
- **LAYER_COST, CHEAP: a distribution per layer is affordable, and far from
  free.** Ten distributions were written and type-checked inside the hour, so
  there was no fallback. A layer costs about 13 lines of declaration before
  its first line of code, most of it the same everywhere (`version`,
  `requires-python`, the build backend, the package path); `pyproject.toml`
  has no way to share them. An empty layer costs those 13 lines and five
  directories.
- **DECLARED_ONCE, TYPING_PACKAGE: for.** The checker's config is generated
  from the `pyproject.toml` files; the edges are written nowhere else.
- **TYPING_CAN: for.** In one run the checker reports, from the declarations
  alone: a layer the child doesn't declare, a layer above it, the foreign
  `toybank` (only its binding and the world side may import it), a gated
  standard-library module, and a test importing a layer that neither its layer nor its group declares.
- **SKIP_TO_OWNER: holds.** The parent names `AccountNumber`, which the bank
  passes on, so it declares the binding.
- **PEERS: holds.** The child and the parent never name each other; the
  root hands the parent's note to the child.
- **AUTHORITY, WITHIN: hold, by convention.** The bank asks for a `Guardian`
  to open a minor's account, and only the root makes one. Any strict code
  could construct one; Python has no unforgeable value.

Unchecked here: effectful builtins (BUILTINS), standard-library modules but
the six gated, a third-party import from a strict layer (`pytest` resolves
for every layer: TYPING_GAPS), anything at run time (RUNTIME_CAN's hook is
not wired), and unused edges (EDGE_USED; there is no conformance helper).

## Each rule against a lower-friction policy

| Rule | Lower-friction alternative | What goes wrong |
| --- | --- | --- |
| Amount is distinct from a count | Both are numbers | Three coins are taken for 75 cents; 5 cents for 5 dollars |
| A Coin is opaque, with its value | A coin is inspected directly | A nickel is bigger than a dime, so it's taken to be worth more |
| The child turns an IOU into a Claim or a Debt, once | The child holds IOUs | The child counts what they owe a sibling as savings |
| Each jar exposes only its own operation | One pile with labels | The give jar gets spent |
| The bank needs a guardian's capability | The child opens an account | Refused: a minor can't sign a contract |
| Price, Payment, Change are aliases of Amount | All three are bare `Amount` | Nothing a checker sees. A reader of `pay(Amount, Amount) -> Amount` can't tell which argument is which |

## Earlier findings, still true

1. **A layer hides a lower type exactly where its side interprets it**
   (INTERPRET), as above. No blanket newtype for a type passed on.
2. **An alias is wanted where one type holds several roles on one side** (a
   price, a payment and change at the store), and nowhere else. Its failure
   is a reader's, never a checker's.
3. **An invariant between values is a check at run time.** Change needs
   payment ≥ price; `store.pay` raises (BETWEEN_VALUES).
4. **Peers meet through a layer both name**, and the root wires them; the
   graph is a diamond, child and parent above iou, above money.
5. **A skip edge.** The child names money directly and through iou; each edge
   is declared (SKIP). It is also why wrapping in iou can't shield the child.
6. **Place value is not a layering case.** It is the structure of one
   representation, not a chain of layers.

## What the policy didn't answer

- **Whether an opaque type forwards the lower type's operations.** Here
  every wrapper did, so it contained no change to them. One that didn't
  would be interpreting the type (INTERPRET), not wrapping it.
- **Which layer owns a sum across currencies.** Here money, as `Purse`: it
  is money's concept, and the child only uses it.
- **Which layers count as "between" for wrapping.** Here, those that pass on
  the type the change reaches.
- **How a root is tested.** Its test performs effects, on an in-memory
  foreign bank, so it is no strict test layer (TEST_ROOT).
- **Whether a binding and an interpreter want tests of their own.** Here, none
  (FEW): 17 and 7 lines, exercised by the root's test.
- **Whether an alias in a strict layer's namespace (`type Price =
  money.Amount`) re-exports another layer's type** (OWN_TYPES). It was taken
  as the layer's own name for a role (ALIAS); OWN_TYPES_CHECK would need to
  tell the two apart.

[cases]: case-studies.md
[policy]: policy.md
[check]: kids-finance.d/check.sh
[layers]: kids-finance.d/layers.py
[across]: kids-finance.d/across-currencies.py
