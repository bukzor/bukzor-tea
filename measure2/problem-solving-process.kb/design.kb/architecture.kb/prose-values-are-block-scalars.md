---
label: PROSE_IS_BLOCK
standing: user
why:
  - which-file-formats.md
  - ../requirements.kb/prose-where-underdefined.md
authority:
  address: "25182370"
  words: "all freeform strings use block notation, the trailing |"
  about: how a role writes prose values in its YAML records, after an unquoted colon made a verdict malformed
---

# Every prose value in a record is a `|` block

> [!@bukzor] 2026-12-13, 25182370
>
> i'd recommend one or both:
>
> - all freeform strings are values of an object attribute. i.e. always prefixed with an `x:` such that a further x: doesn't change the meaning
> - all freeform strings use block notation, the trailing |

> [!@bukzor] 2026-12-13, 25182370
>
> i'd never recommend >-. and i'd not encourage conditional behavior

> [!DRAFT] agent-authored 2026-12-13, 25182370, vetoable: of the two
> recommended, the second was taken, as one unconditional rule: every
> prose value, list items included, is a `|` block; never `>-`, never a
> quoted string, never "if it holds a colon"
> (`measure2/driver-script.kb/2026-12-13-006-lint-judges-what-git-would-keep.md`,
> step 4; the rule itself is in `measure2/questions/CLAUDE.md`).
