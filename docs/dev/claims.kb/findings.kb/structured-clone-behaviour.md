---
label: STRUCTURED_CLONE
standing: bare
verify: cd spikes/worker-split && pnpm install && node --test test/clone.test.ts
---

# What `postMessage`'s structured clone does to the values a command might hold

Ten tests pin what crosses a message channel in Node 22. They describe the
platform, so they passed on the first run and there is no library code for
them to fail against.

- Functions and symbols throw `DataCloneError`. The message quotes the
  function's source and names no command.
- A class instance arrives as a plain object, its prototype and methods
  gone. A custom `Error` subclass arrives as the nearest built-in
  `Error`, its class and extra fields gone. A getter is read once and
  arrives as a plain field. None of these three raises an error.
- A field that is `undefined` is preserved, unlike in JSON, where the
  field would vanish.
- `Date`, `Map`, `Set`, `bigint` and built-in errors survive with their
  types, and so does every `IDBValidKey` shape that the spec's A.2
  mentions.
- A transferred `ArrayBuffer` is detached on the sending side.
- A command tree of plain data crosses intact and compares equal to the
  original.

So "cloneable" is a wider domain than "JSON", and it fails silently for
classes. [DATA_VALUE_DOMAIN][domain] turns on that difference.

Tested between `worker_threads` and a `MessageChannel` in Node, not in a
browser.

Evidence: [what structured clone does][ws].

[ws]: ../../../../spikes/worker-split/README.md#what-structured-clone-does-testclonetestts-via-messagechannel
[domain]: ../decisions.kb/data-value-domain.md
