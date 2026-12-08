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

Its host has a module for each class of cause the asker causes
(`ASKER_PERFORMER`, in [`python/traces.py`][traces]): `Double(n)`'s gives
`Doubled(n, 2 * n)`; `Hello()`'s and `Log(n)`'s do nothing.

## Its traces

[`traces/asked-twice.jsonl`][trace] is the records of the monitor `asker` of its
run while its host starts it, then gives two asks together, `Ask(5)` and `Ask(7)`
(`ASKED_TWICE`, in [`python/traces.py`][traces]). Each `Doubled` is appended
behind the second ask, so the views drawn are `View(0)`, `View(10)` and
`View(24)`.

[`traces/two-side-by-side.jsonl`][two] is the records of the monitor `askers` of
the run of two askers side by side (`MachinePair(Asker(), Asker())`, a
[composition][composition]), on the same host and through the same script. Each
is given both asks, each in its place, and only the doublings it caused: the
last view drawn is `(Placed(0, View(24)), Placed(1, View(24)))`.

[program]: ../README.md#a-program
[py]: ../../python/ask.py
[traces]: ../../python/traces.py
[trace]: traces/asked-twice.jsonl
[two]: traces/two-side-by-side.jsonl
[composition]: ../README.md#composition
