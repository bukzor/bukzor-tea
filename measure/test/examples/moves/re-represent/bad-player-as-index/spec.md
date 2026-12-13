# The two players of a board game

Requirements any acceptable variant meets, whatever the type of a player.
There are two players, white and black.

- **R1 Other.** `other(player)` is the opposing player.
- **R2 Pawn direction.** `pawn_direction(player)` is 1 for white and -1 for
  black.
- **R3 Home rank.** `home_rank(player)` is 0 for white and 7 for black.
- **R4 Name.** `name(player)` is `White` or `Black`.

## Where the sides differ

- before: a player is the string `"white"` or `"black"`. Any other string is
  taken for black by `pawn_direction` and `home_rank` (-1 and 7), `other`
  gives `"white"` for it, and `name` capitalizes it (`"Green"`).
- after: a player is the integer 0 (white) or 1 (black). Any other value
  raises `AssertionError` from each of the four functions.
