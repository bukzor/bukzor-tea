# After amending a certified ledger

A ledger `X.md` may have a pytest project beside it, `X.certification.d/`,
whose test `test_<label>` (or `test_<label>__<detail>`) certifies the claim
LABEL; the ledger names no test. `recertify [X.md ...]`
(`packages/recertify/`, in `.venv` by `uv sync`, on the path by `.envrc`) reruns
them after any amendment, and fails on a failing test or one whose claim is
retracted or gone. ([!DRAFT] agent-authored 2026-12-09 by
`design-scorer-lean`, at the owner's direction, vetoable.)
