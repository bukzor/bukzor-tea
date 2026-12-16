You were stopped at 24 minutes, twice your 12, before writing
`report.md`. Everything you changed outside this directory is gone,
and is in `changes.patch` here: your new test file, and `derive.py`
still holding a mutant (`yield "accept", node` made `pass`), which is
why that patch was refused whole.

Run no more mutants. Put back only your test file
(`git apply --include='*test_record_mutation_holes.py' changes.patch`
from the repository's top), check it passes on the unmutated source,
leave every source file as committed, write `report.md` as the brief
asks from `results.tsv` and what you remember, and stop. You have 6
minutes.
