# Requirements: short command-line flags (`pkg.args`)

`parse(argv)` returns `Options(verbose=False, force=False, output=None,
paths=[])` from a sequence of argument strings, read left to right.

- R1 `-v` sets `verbose`; `-f` sets `force`.
- R2 `-o` takes the next argument, whatever it is (even `-v`), as `output`;
  with no next argument `StopIteration` is raised.
- R3 An argument that does not start with `-` (including the empty string)
  is appended to `paths`, in order; flags and paths may be mixed.
- R4 Any other argument starting with `-` raises `ValueError(arg)` (as
  `-x`, `--verbose` and `-vx`).
- R5 No arguments give the defaults; each call has its own `paths` list.

## Where the sides differ

- D1 before: flags may be combined in one argument, each letter read in turn:
  `-vf` is `-v -f`; `-vfo out` is verbose, force and output `out`. `-o` may be
  followed in the same argument by its value, `-oout`, which is output `out`,
  and `-ofv` is output `fv`. A lone `-` is accepted and means nothing (it is
  no path, and sets nothing). Any unknown letter, with its argument, raises
  `ValueError(arg)`.
- D2 after: each flag is a whole argument; `-vf`, `-oout` and a lone `-` all
  raise `ValueError(arg)`.
