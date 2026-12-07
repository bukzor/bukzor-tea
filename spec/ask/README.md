# The asker

A [program][program], [`python/ask.py`][py], that causes events with results. It
asks its host to double each number it is given, and totals the doublings.

## Events

| Event               | Whose     | What the asker does                           |
| ------------------- | --------- | --------------------------------------------- |
| `Started()`         | the host  | it holds it, and causes `Hello()`             |
| `Ask(n)`            | the asker | it holds it, and causes `Double(n)`, `Log(n)` |
| `Doubled(n, d)`     | the asker | it holds it, and adds `d` to its total        |
| `Hello()`, `Log(n)` | the asker | causes them; neither has a result             |
| `Double(n)`         | the asker | causes it; its result is a `Doubled`          |

Its state is its total, an integer, and `init` is `0`. It holds `Each(Started)`,
`Each(Ask)` and `Each(Doubled)` in every state. Its view is `View(total)`.

## Its host

Its test host's modules (`asks`, in [`python/traces.py`][traces]) are caused
`Double(n)` and give `Doubled(n, 2 * n)`; caused `Hello()` or `Log(n)`, they do
nothing.

## Its trace

[`traces/asked-twice.jsonl`][trace] is the records of the monitor `asker` while
the test host starts it, then gives two asks together, `Ask(5)` and `Ask(7)`
(`ASKED_TWICE`, in [`python/traces.py`][traces]). Each `Doubled` is appended
behind the second ask, so the views drawn are `View(0)`, `View(10)` and
`View(24)`.

[program]: ../README.md#a-program
[py]: ../../python/ask.py
[traces]: ../../python/traces.py
[trace]: traces/asked-twice.jsonl
