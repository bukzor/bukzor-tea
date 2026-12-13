# A directory of users by id

Requirements any acceptable variant meets, whatever ids it accepts besides
integers. A `Directory` is built from a mapping of integer ids to
`User(name, email)`.

- **R1 Load.** `load(id)` is the user with that integer id; an id not in the
  mapping raises `KeyError`.
- **R2 Link.** `link(id)` is `/u/<id>`; it does not look the id up, so an id
  not in the mapping has a link.
- **R3 Display name.** `display_name(id)` is the loaded user's name; an
  unknown id raises `KeyError`.
- **R4 Mention.** `mention(id)` is `[<display name>](<link>)`; an unknown id
  raises `KeyError`.

## Where the sides differ

- before: an id may also be a string of digits or `None`. A digit string is
  read as its integer in all four (`load("7")` is user 7, `link("7")` is
  `/u/7`); `"abc"` raises `ValueError`. `None` is no one: `load(None)` raises
  `KeyError`, `link(None)` is the empty string, `display_name(None)` is
  `nobody`, and `mention(None)` is `[nobody]()`.
- after: an id is an integer, and nothing is converted. `load("7")` and
  `display_name("7")` raise `KeyError` (no such key), `link("7")` is `/u/7`
  and `link(None)` is `/u/None`; `load(None)`, `display_name(None)` and
  `mention(None)` raise `KeyError`.
