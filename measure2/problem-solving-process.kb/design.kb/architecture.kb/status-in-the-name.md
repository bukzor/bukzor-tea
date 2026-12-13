---
label: STATUS_IN_NAME
standing: agent
verdict: rejected
why:
  - typed-directories.md
  - ../requirements.kb/state-is-derived.md
  - ../requirements.kb/named-givens.md
---

# Carry an answer's status in its directory's prefix

Rejected by the devising session: a change of status would rename the
path, and every given that points at the path would break. Status is
derived. Revisit only if givens stop being paths.
