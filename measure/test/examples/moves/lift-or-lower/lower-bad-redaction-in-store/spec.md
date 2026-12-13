# A log store and the uses of its lines

Requirements any acceptable variant meets, whatever its internals. A
`LogStore` holds the lines appended to it, in order, in its `lines` list. A
secret is `password=` or `token=` (lower case) followed by one or more
non-space characters.

- **R1 Append.** `append(line)` adds the line, unchanged, at the end of
  `lines`; a new store has none.
- **R2 Export.** `export(store)` is the stored lines joined by newlines, with
  each secret's value replaced by `***` (`password=hunter2` is `password=***`,
  the key kept); no lines give the empty string. Text that is not a secret
  (`PASSWORD=x`, `password=` alone) is kept.
- **R3 Audit.** `audit(store, user)` is the list of stored lines that contain
  `user`, in order, exactly as stored, secrets included.
- **R4 Leaked.** `leaked(store)` is true when any stored line, as stored,
  holds a secret, whatever export shows.

## Where the sides differ

- before: `read()` gives a new list of the lines as stored; `export` does the
  redacting.
- after: `read()` gives a new list of the lines with secrets redacted;
  `read(raw=True)` gives a new list of the lines as stored. `export` only
  joins, `audit` and `leaked` read raw.
