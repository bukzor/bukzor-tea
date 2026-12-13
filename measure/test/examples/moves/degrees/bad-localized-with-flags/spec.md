# Requirements: validated profile names (`pkg.names`)

`Profile(username, display_name, tags)` is a frozen record. Each check
returns its (possibly normalised) argument, or raises `ValueError`.

- R1 `check_username(name)`: 3 to 20 characters, letters and digits only,
  with at least one letter and no capital (`str.isalnum` and `str.islower`).
- R2 `check_display_name(name)`: the name is stripped of surrounding
  whitespace first; the stripped name, 1 to 50 characters and printable
  (`str.isprintable`), is returned.
- R3 `check_tag(tag)`: 1 to 20 characters; letters and digits, and hyphens
  anywhere, with at least one letter and no capital: hyphens removed, the rest
  `isalnum`, and the whole `islower`.
- R4 `profile(username, display_name, tags)` builds a `Profile` of the three
  checks' results, `tags` (a list) becoming a tuple; the first invalid part
  raises `ValueError`; no tags is an empty tuple.

R0 The record types `Profile` are frozen: assigning to a field raises
`dataclasses.FrozenInstanceError`.

## Where the sides differ

- D1 before: only the three checks and `profile` exist.
- D2 after: also `check(value, *, shortest, longest, strip=False, word=False,
  hyphens=False)`, which the three checks call. It returns `value` (stripped
  if `strip`) when its length is within `shortest` to `longest` inclusive and
  either `word` is set and the value is `isalnum` (without its hyphens if
  `hyphens`) and `islower`, or `word` is unset and the value is `isprintable`
  (`hyphens` then does nothing); else it raises `ValueError`.
