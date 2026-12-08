# Kids' finance, modelled

> [!DRAFT] agent-authored 2026-12-08 by the session `python-layering`: pass 2
> of the sprint, the second case of [the case studies][cases] against [the
> policy][policy]. Unruled.

## The model

The representation is coins, bills and numerals.

```
money     roles: Coin (penny, nickel, dime, quarter), Bill, Amount (in cents)
iou       roles: IOU (debtor, creditor, Amount)
store     roles: Price, Payment, Change: each an Amount
bank      roles: Account; opened for a minor only with a guardian's capability
child     roles: SpendJar, SaveJar, GiveJar; Claim, Debt (from an IOU)
parent    roles: Wallet; Claim, Debt
```

Declared, in [the policy's format][format]:

```
money:
iou: money
store: money
bank: money
child: money iou store
parent: money iou bank
```

The composition root is the family. It wires the child and the parent
together, and it gives the parent the capability to open an account for the
child.

## Each rule against a lower-friction policy

| Rule | Lower-friction alternative | What goes wrong |
| --- | --- | --- |
| Amount is distinct from a count | Both are numbers | Three coins are taken for 75 cents; 5 cents for 5 dollars |
| A Coin is opaque, with `value()` | A coin is inspected directly | A nickel is bigger than a dime, so it's taken to be worth more |
| The child's submodule for `iou` gives a Claim or a Debt, never a bare IOU | The child holds IOUs | The child counts what they owe a sibling as savings |
| Each jar exposes only its own operation | One pile with labels | The give jar gets spent |
| The bank needs a guardian's capability | The child opens an account | Refused: a minor can't sign a contract |
| Price, Payment, Change are aliases of Amount | All three are bare `Amount` | Nothing a checker sees. A reader of `pay(Amount, Amount) -> Amount` can't tell which argument is which |

## Findings

1. **An edge's submodule hides a lower type exactly where this side
   interprets it.** This answers the newtype question. "Dad is holding my $5"
   is one IOU, a Claim to the child and a Debt to Dad. Each side's submodule
   turns the IOU into its own role once, checking the direction there. If the
   IOU spread through the child's universe, every site would have to check the
   direction. An Amount needs no interpreting, so it passes through under its
   own name. No blanket newtype for leaked types: this is "one role per
   invariant" applied at the edge.
2. **The alias earns a narrower place than "at every boundary".** It is
   wanted where one type holds several roles on one side: a price, a payment
   and change are all Amounts at the store. Where an Amount means only an
   amount, the lower universe's name is the right name. The failure without an
   alias is a reader's, never a checker's, so at most it's a lint.
3. **Invariants between values aren't the role types' job.** Change needs
   payment ≥ price, a fact relating two values. Only a dependently typed
   language (Lean) puts that in a type; elsewhere it is a check at run time.
4. **Peers meet through a universe both name.** The parent and the child
   never name each other. They exchange Amounts and IOUs, and the composition
   root wires them. The owner's "a submodule per other layer" holds per edge,
   and peers have no edge. That makes the DAG a diamond (child and parent
   above iou, above money), the shape school and home lacked.
5. **A skip edge.** The child names `money` both directly and through
   `iou`; forbidding the skip would make `iou` or `store` re-export what the
   child uses of `money`, names that are not theirs to give. The owner has
   since ruled that a declared edge may skip ([the policy][policy], SKIP).
6. **Pass 1's findings hold.**
   - No exception mechanism: the account opens through a capability.
   - Within one universe, parties are told apart by capability: the three jars
     hold the same coins and differ by what each lets you do.
7. **Place value is not a layering case.** It is the structure of one
   representation, not a chain of universes. The case studies counted it as
   depth, and it gives no evidence on strict versus relaxed.

[cases]: case-studies.md
[policy]: policy.md
[format]: policy.md#declaring-a-layering
