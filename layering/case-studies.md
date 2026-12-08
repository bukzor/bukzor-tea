# Case studies for a layering policy

> [!DRAFT] agent-authored 2026-12-07 by the session `python-layering`, with
> the owner. The two initial cases are the owner's choice ("accepted"); the
> criteria and the scoring are the agent's, vetoable. The owner's rulings that
> shape this file are quoted in [the brief][brief].

A case study is good when it can force or falsify a rule of the policy. The
criteria below come from what the policy must be (language-neutral, each rule
paying for its friction), not from any example offered.

## Criteria

1. **Bites.** Some lower-friction policy fails observably on it, so the case
   decides between policies.
2. **Independent evidence.** A failure history recorded by others: CVEs,
   incidents, migrations, written policy.
3. **Two levels.** One representation used at two levels with different
   meanings, and one layer holding several roles over one representation.
4. **Capabilities.** Authority must flow between layers; ambient access is a
   known failure.
5. **Shape beyond a chain.** Siblings, nesting, or recursion.
6. **Fits on paper.** Specifiable whole, without a language, in a sprint.
7. **Unsettled.** Its field's layering is contested or known broken, so a
   method has something to find, not only reproduce.

Across cases: domains apart from one another, so the rules don't overfit one.

## The initial two

The owner's constraint: each "seven-year-old compatible", in a domain children
are conversant with, so that what is hard is the rules and never the domain.
What that costs: criterion 7 (children's conventions are settled), and part of
criterion 2.

### School and home

- One name, many meanings: "Mom" in each household; two Sams in one class
  become "Sam B." at the school's level.
- The same layer used twice: at grandma's, "Mom" said by your mom means
  grandma. (Modelled, it is not a layering case: [finding 5][home].)
- Capabilities: who may collect a child is decided by the pickup list or the
  family's code word, never by a name. The breach: "your mom sent me".
  Schools write this down as policy.
- Carry without inspecting: a sealed note in the backpack. The nurse phones a
  parent directly (modelled, a capability and no breach: [finding 1][home]).
- Shape: classes in a school, siblings in different classes sharing parents.

### Kids' finance

Bounded to what a seven-year-old does: earning (allowance, chores), keeping
(piggy bank, jars, a parent holding it), spending (prices, change), owing
(IOUs) and giving (gifts). Interest, credit and taxes are out.

- One representation, several roles: three coins are not 75 cents; a nickel
  is bigger than a dime and worth less; 5 cents and 5 dollars share a numeral.
- Several roles in one layer: the save, spend and give jars hold the same
  coins.
- The same layer used twice: "Dad is holding my $5" is Dad's wallet at one
  level and the child's money at the other.
- A promise in place of a value: an IOU between siblings.
- Depth: place value, by pennies, dimes, dollars and tens, in making change.
  (Modelled, it is not a layering case: [finding 7][finance].)
- Capabilities: the piggy bank is the child's to open; a bank account opens
  only through a parent.

Its actors overlap the first case's (parents, siblings); what each case is
about does not (names and whom they denote; amounts and what they are worth).

## How the initial two did

> [!DRAFT] agent-authored 2026-12-08, after passes 1 and 2. Unruled.

They forced the rules about authority and roles: capabilities, one role per
invariant, a carrier's type parameter, nesting, peers meeting below. Two of the
features they were chosen for dissolved under modelling (grandma's "Mom",
place value).

They can't decide the questions now open (hiding, aliases, skip edges,
exceptions). Those are mostly about what a change costs, and both cases are
static: with no change to propagate, a lowering can count only the cost of
strictness, never its benefit. The best evidence on skip edges came instead
from a network stack's history (NAT against FTP and SIP, the IPv6 migration).
Untested by both: ambient effects such as a clock, and exceptions.

The agent's proposal: keep both, and give each a change event.

- Kids' finance: the family moves to a country with other coins. Independent
  evidence: Britain's decimalisation (1971), the euro's changeover (2002).
- School and home: the child changes schools, or pickup moves from a list to
  an app.

Then a third case, not for children, against overfitting before the open
questions are ruled: nested address translation. Linux's fifth page-table
level (`p4d`, 2017) touched every page-table walker (skip edges); `__user`
checked by `sparse` is an alias with a lint, kept for two decades (hiding,
aliases); `copy_from_user` is the sanctioned crossing (exceptions).

## Potential future work

Each was weighed for the initial two and not chosen. ● strong, ◐ partial,
○ weak, by the criteria above.

| Case | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Process isolation | ● | ● | ● | ● | ● | ◐ | ● |
| Nested address translation | ● | ● | ● | ● | ◐ | ● | ◐ |
| Macro hygiene and staging | ● | ◐ | ● | ○ | ● | ● | ◐ |
| XSS in web scripting | ● | ● | ● | ○ | ● | ◐ | ◐ |
| Units of measure | ● | ● | ● | ○ | ○ | ● | ○ |
| The OSI layers | ◐ | ◐ | ◐ | ○ | ○ | ○ | ○ |

- **Process isolation**: containers and namespaces, where a path, a uid, a pid
  and an fd each mean something per namespace (uid 0 inside is not uid 0
  outside); capability filesystems (Capsicum, WASI's preopened directories).
  Its escapes keep coming; runc's CVE-2024-21626 was an fd leaking across the
  boundary.
- **Nested address translation**: guest-virtual, guest-physical,
  host-virtual, host-physical; user and kernel pointers; DMA addresses. One
  integer, six meanings, one layer used twice. Linux's `__user` annotation is
  a role type adopted because the confusion kept causing bugs; CHERI and
  IOMMUs are capabilities in hardware.
- **Macro hygiene and staging**: one language at compile time and at run time,
  to any depth; variable capture is role confusion over names.
- **XSS in web scripting**: `str` meaning HTML, script, style or URL by
  context; contexts nest in any order (html-in-css-in-js), so the shape is a
  grammar, not a stack. Escapers are the boundary's translators. The industry
  converged on distinct types (SafeHtml; the browser's Trusted Types).
- **Units of measure**: roles over `float` (Mars Climate Orbiter; the Gimli
  Glider); little else.
- **The OSI layers**: the clearest case of carrying a payload without
  inspecting it, with well-known sanctioned breaches (NAT, firewalls, TCP's
  checksum over IP's pseudo-header). Weak elsewhere: a strict chain of
  look-alike layers, whose answer is known, and whose session and
  presentation layers the field abandoned.

Not cases, but evidence: the split of Python 2's `str` into `bytes` and `str`
measures a decade's cost of one distinct type, against the friction test.

A limit shared by every case above, the initial two included: each is code for
a domain already layered, so the domain dictates the cut. None tests code
whose layering nothing outside it dictates.

Children's domains weighed for the second case and not chosen: pretend play
(the owner: "i don't love pretend play"), the clock, LEGO (every brick fits
every brick: how a ball of hair forms), sports, the library, making a
sandwich, the zoo, animals and kids' biology, kids' science.

[brief]: ../.claude/todo.kb/2026-12-07-001-How-to-layer-Python.md
[home]: school-and-home.md
[finance]: kids-finance.md
