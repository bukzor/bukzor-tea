# Spec: a pottery studio's firings

Package `pkg`. The modules `clay`, `loads`, `kilns`, `history` and `schedule`
are the same on both sides; `firing` differs (below).

## Clay (`pkg.clay`)

- C1 Four bodies, by name in any case: earthenware (cone 4, 6% shrinkage,
  porous), stoneware (cone 6, 12%), porcelain (cone 10, 14%), raku (cone 1,
  5%, porous). Any other name is an error.
- C2 A cone's temperature: cone 1 is 1137 C, 4 is 1186, 6 is 1222, 10 is 1285.
- C3 A wet size after firing shrinks by the body's percentage, to 0.1 mm.

## Loads (`pkg.loads`)

- L1 A piece comes from a sheet row: name, clay, grams (positive), mm,
  glazed (`y`, `yes` or `1`).
- L2 A load is its pieces: its weight is their sum, its thickness the
  thickest, it is glazed if any piece is, and its hottest body is the one
  maturing hottest. An empty load, or bodies more than two cones apart,
  is an error.
- L3 A load is **thick** when its thickest piece is above 10 mm, and
  **heavy** when it weighs above 20 000 g.

## Firing (`pkg.firing`)

`firing(load)` gives five segments, each a name, a temperature and minutes.
Each starts at the temperature the one before reached; a ramp's minutes
are its degrees at its rate, rounded up.

- F1 candle: hold at 90 C, 120 min for a thick load, otherwise 60.
- F2 bisque: ramp to 600 C at 100 C/h for a heavy load, otherwise 150.
- F3 top: ramp to the hottest body's cone temperature at 150 C/h for a
  glazed load, otherwise 200.
- F4 soak: hold at the top, 20 min for a thick load, otherwise 10.
- F5 cool: ramp down to 1000 C at 150 C/h for a glazed load, otherwise 300.

## Kilns (`pkg.kilns`)

- K1 Three kilns: test (20 l, 2.4 kW, 1300 C), studio (90 l, 7.2 kW,
  1290 C), big (200 l, 11 kW, 1260 C).
- K2 A load needs a litre per 400 g, rounded up, at least 1. It goes in the
  smallest kiln that holds it and reaches its hottest body's temperature;
  if none does, an error.

## Schedule (`pkg.schedule`)

- S1 The program has a line per segment: `Seg <n>: <name> to <C> C over
  <min> min`, numbered from 1.
- S2 The duration is the segments' minutes as `h:mm`; the firing is done
  at the start plus that duration, as `Mon 14:05`.
- S3 The cost in pence is the kiln's kW × 0.6 × hours heating × 28,
  rounded; the cool segment draws nothing.

## History (`pkg.history`)

- H1 A kiln's last firing is its latest day, or none.
- H2 Element hours: each firing's minutes, doubled above 1000 C, in hours
  to 0.1.
- H3 Service is due at 40 firings or 300 element hours.
- H4 The average firing, in whole minutes; a kiln never fired is an error.

## Where the sides differ

`pkg.firing` only. Side a has a function per step (`candle`, `bisque`,
`top`, `soak`, `cool`), named constants and `ramp_minutes`, composed by
`firing`; side b computes all five steps inline in `firing`.
