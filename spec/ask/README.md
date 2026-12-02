# The asker

A [program](../README.md#a-program) that exists to exercise what
[the canvas](../canvas/README.md) does not: commands, tags and replies. It asks
an interpreter to double each number it is given, and totals the answers.

## Ports

| Port            | Kind         | Values                                           |
| --------------- | ------------ | ------------------------------------------------ |
| `/ask`          | edge-input   | an integer `n`                                   |
| `/answer`       | edge-input   | an integer: the route the doubling replies on    |
| none            | level-input  | `null`                                           |
| a doubling      | edge-output  | `Cmd({"double": n}, "/answer")`                  |
| a note          | edge-output  | `Cmd({"log": n}, None)` and `Cmd("hello", None)` |
| `subscriptions` | level-output | `[]`                                             |
| `view`          | level-output | `{"total": total}`                               |

The state is one integer, `total`. `init` is `(0, [Cmd("hello", None)])`.

## `update`

| Message             | State               | Commands, in order                                       |
| ------------------- | ------------------- | -------------------------------------------------------- |
| `Msg("/ask", n)`    | unchanged           | `Cmd({"double": n}, "/answer")`, `Cmd({"log": n}, None)` |
| `Msg("/answer", m)` | `total = total + m` | none                                                     |

## A trace, worked by hand

[`traces/hand-written.jsonl`][trace] was written by hand from the tables above,
not exported from the Lean loop. `level_in` is `null` and `subscriptions` is
`[]` on every line. A cell of the sent column reads tag, reply route, request.

| Line | Arrival                    | Sent                                                                     | Pending after | `total` | Why                                         |
| ---- | -------------------------- | ------------------------------------------------------------------------ | ------------- | ------- | ------------------------------------------- |
| 1    | `Dispatch(Msg("/ask", 5))` | 0, none, `"hello"`; 1, `/answer`, `{"double": 5}`; 2, none, `{"log": 5}` | 1             | 0       | `init`'s command leaves first               |
| 2    | `Dispatch(Msg("/ask", 7))` | 3, `/answer`, `{"double": 7}`; 4, none, `{"log": 7}`                     | 1, 3          | 0       | tags go on counting                         |
| 3    | `Reply(3, 14)`             | nothing                                                                  | 1             | 14      | replies arrive in any order                 |
| 4    | `Reply(1, 10)`             | nothing                                                                  | none          | 24      | delivered as `Msg("/answer", 10)`           |
| 5    | `Reply(3, 99)`             | nothing                                                                  | none          | 24      | dropped: a second reply to tag 3            |
| 6    | `Reply(2, 1)`              | nothing                                                                  | none          | 24      | dropped: the command with tag 2 wanted none |
| 7    | `Reply(9, 1)`              | nothing                                                                  | none          | 24      | dropped: no command has tag 9               |
| 8    | `None`                     | nothing                                                                  | none          | 24      | nothing arrived                             |

[trace]: traces/hand-written.jsonl
