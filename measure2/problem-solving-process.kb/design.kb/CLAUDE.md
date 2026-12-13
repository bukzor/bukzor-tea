# design.kb -- where a new file goes

One claim per file, under the rung whose question it answers. The
rung's own `.md` defines it; the claims it holds live in its `.kb/`.

- A property the process must have, checkable without knowing how it is
  built -> `requirements.kb/`.
- How it is built -> `architecture.kb/`. An opinion nobody has ruled on
  goes there as an open claim that says what would close it, never
  into a requirement.
- A claim that would be revisited if some other claim collapsed ->
  name that claim in `why:`, whatever rung it sits on.
- Evidence the design assumes but does not argue -> `background.kb/`.
- A question with two or more contending answers -> a decision point:
  `X.md` beside `X.kb/`, one file per answer, declined ones struck with
  `verdict:`.
