---
label: READS_INTO_ENGLISH
standing: user
why:
  - ../mission.md
---

# A line of Python reads into English as a sensible statement

Each line of the library, and of a program written with it, can be read
aloud as a true statement about the thing it names. A line whose reading
is false, vague, or needs a paragraph to defend is renamed, retyped or
removed.

> [!@bukzor] a6eaef15 line 131: "your goal is minimality, rationality for the
> code at hand. aggressively refactor, rename until everything "makes sense"
> lines of python should "read into english" as sensical statements." Their
> good example, `class Response: number: RequestNumber`, reads "Every response
> has a number, which is a RequestNumber"; their bad one, `class Request:
> response_as: Kind[Message]`, reads "Every request has a 'response as', which
> is the kind of a message." And: "These are examples, meant to clarify, not
> to define your task."

This is the test a design is "rational" by. It serves the ledger's
`FORMAL` ("and to informal reasoning"): a line that reads as a statement
is a line a person can reason from.
