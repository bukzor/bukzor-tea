# pair-01: tolls

`pkg.tolls.toll(axles: int, hour: int) -> int` returns a whole-number toll.

- Base price by axles: more than 4 gives 12; 3 or 4 gives 8; 2 or fewer (including 0 and negatives) gives 4.
- Adjustment by hour: an hour below 6 halves the base price with floor division (12 -> 6, 8 -> 4, 4 -> 2); an hour of 17 or more doubles it (24, 16, 8); hours 6 to 16 leave it unchanged.
- The hour is not range-checked: negative hours count as early, hours above 23 count as late.
- No errors are raised or defined; both arguments are used as plain integers.

## Where the sides differ

Observable behaviour of `toll` is the same. The y side also offers two public helpers, `base(axles)` (the base price) and `adjusted(price, hour)` (the hour adjustment of a given price); the x side offers only `toll`.
