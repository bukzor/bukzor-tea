---
label: F2_CLOSED_UNION
standing: agent
why:
  - ../python-implementation.md
---

# F2 describes a message type in TypeScript terms

F2 should say "a closed union of data types" and name how each language
writes one.

> [!DRAFT] agent-authored 2026-11-27, vetoable

F2 now reads:

> **F2. Messages are data.** A message type is a discriminated union with
> no functions inside.

"Discriminated union" is the TypeScript name for a union of objects that
share a tag field. In Python, which the library will probably also be
implemented in ([input][py]), the same thing is a union of classes, and
the discriminator is the class, with `match` as the test. The sentence
is true there but would send a reader looking for a tag field that does
not exist.

Proposed text:

> **F2. Messages are data.** A message type is a closed union of data
> types (tagged objects in TypeScript, classes in Python) with no
> functions inside.

What counts as data in Python, such as hashable fields and no `NaN`, is
a separate question, owned by the data-value decision, and this edit
leaves it alone. Whether a class counts as a function is the
[acceptance wording][aw]'s.

[py]: ../python-implementation.md
[aw]: acceptance-function-wording.md
