# Kids' finance, lowered into Python, with its change event run

> [!DRAFT] agent-authored 2026-12-08 by the session `python-layering` and its
> sub-agent for unit 003: the second case of [the case studies][cases]
> against [the policy][policy], lowered into Python (LOWERED,
> FOREIGN_IN_CASES). Unruled.

Everything measured here is rerun by [`kids-finance.d/check.sh`][check], on
Python 3.13.14 and basedpyright 1.40.2.

## What the change event showed

The family moved to Japan: other coins, other bills, and an Amount counted in
yen, which have no minor unit. The move was run twice from the same start:
once with iou and store passing money's Amount on, once with each giving
opaque types of its own.

**Wrapping contained nothing.** Both variants broke in the same seven files,
with the same 70 checker errors, and were mended by the same 87 changed
lines. The source of iou, store, child and parent was untouched in both. The
wrapping had cost 45 lines and five classes before the move came, and saved
none.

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

Each test layer declares, beside `pytest`, the layers its tests name; for
every strict layer that is its own list again. The root, `family`, is outside `bkz.*` (STRICT_ONLY). It wires the
child and the parent, mints the guardian's capability and hands it to the
parent, and performs the bank's requests.

The trees, side by side so the diffs rerun: `pass/before`, `wrap/before`,
`pass/japan`, `wrap/japan`. [`layers.py`][layers] reads the declarations to
type-check a tree, run its tests, and count a diff per layer.

## Measured costs

| Measure | Passing on | Wrapping |
| --- | --- | --- |
| Cost before any change | none | +72 −27 lines, in iou, store, child, parent and their tests. Five classes (`iou.Sum`; store's private base, `Price`, `Payment`, `Change`), two constructors (`iou.write`, `store.item`), four conversions back (`in_money()`: three in child, one in parent) |
| Checker errors once money alone has moved | 70, in 7 files: bank, family, and the tests of bank, child, iou, parent, store | the same 70, in the same files |
| Lines the move changed | −43 +44 | −43 +44, the same lines |
| Source the move changed | money, bank, family | money, bank, family |
| Source the move left alone | iou, store, child, parent, the binding, its interpreter, toybank | the same |
| What a layer costs (pass/before) | 10 distributions. 121 non-blank lines of `pyproject.toml`, 8 of each 12 the same everywhere, and 12 more in the workspace root, one per layer; each module 5 directories deep. Against 199 lines of source and 68 of tests | the same |

The checker reported every file whose names the move broke. The one change
it could not see, a value (the root's test expects ¥1110 where it expected
$20.35), its test caught.

## Each claim it bears on

- **PASS_OR_WRAP, HIDING: against wrapping, for this event.** Wrapping cost 45
  lines and saved none. What would make it pay is a change to Amount's
  operations (two currencies held at once, where adding across them must
  fail); even then the exits hand the layers above an Amount. Unmeasured.
- **INTERPRET: for.** The one hiding that buys something, the child's Claim
  and Debt from an IOU, guards an invariant (which way the note runs), costs
  one function, and the move left it alone. An Amount needs no interpreting,
  and passed on, it cost nothing.
- **CONTAINED: holds, and is vacuous here.** It stops a change at a wrapping
  layer only for a layer that holds the wrapper's types without declaring the
  wrapped layer. With SKIP, a layer that wants the lower type declares it,
  and kids' finance has no layer that doesn't.
- **GRADES: for, and it carried the result.** A layer above that uses only an
  opaque type's operations is untouched by a change to its representation.
  Amount's field is public in Python; nothing above money read it but bank.
- **ALIAS: for.** The store's aliases cost nothing in the move: an alias of
  Amount moves with Amount.
- **TESTED_BELOW, ALONE: for.** Each layer's tests ran with only the layers
  it reaches on the path, and with no effect: the parent's tests assert the
  requests it emits, and nothing answers them (TEST_ROOT). `uv sync --package
  bkz-strict-child --group tests` installs the child, money, iou and store, and
  not bank or parent.
- **TEST_DEPS, TEST_EDGE: friction with nothing bought.** Every test group
  repeats its layer's dependencies. No test here needed an edge its layer
  lacked, or lacked one its layer had. "A test layer sees what its layer
  sees, plus its group" would have lost nothing in this case.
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
  standard-library module, and a test importing a layer its group lacks.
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

- **Whether an opaque type may offer a way back to the lower type.** Here it
  had to. Such an exit passes the lower type on again (PASS_ON), so
  "an opaque type of its own" contains only what never takes the exit.
- **Which layers count as "between" for wrapping.** Here, those that pass on
  the type the change reaches.
- **Whether a test layer inherits its tested layer's edges.** Here, no, at
  the cost above.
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
