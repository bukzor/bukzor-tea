# Spec: firing

Module `pkg.kiln`: `firing(load: int) -> int` runs four steps in order, each
taking the previous result.

1. heat: `load > 40` is 300, otherwise 240.
2. soak: above 280, add 30; otherwise add 15.
3. cool: above 320, add 60; otherwise add 45.
4. finish: above 370, add 20; otherwise add 10.

Only two paths are reachable from `firing`, since heat has two results:
`firing(40) == 310` (240, 255, 300, 310) and `firing(41) == 410` (300, 330,
390, 410). The other branches of steps 2 to 4 are dead through `firing`.

## Where the sides differ

Side a exposes the steps as functions `heat(load)`, `soak(minutes)`,
`cool(minutes)`, `finish(minutes)`, so their dead-through-`firing` branches
can be called directly; side b has only `firing`.
