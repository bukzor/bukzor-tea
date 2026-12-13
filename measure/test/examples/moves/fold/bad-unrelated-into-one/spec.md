# A server's port and a user's greeting

Requirements any acceptable variant meets, whatever its functions and names.

- **R1 Serving.** `serve(env)` gives `listening on <port>`, where the port is
  the integer in `env["PORT"]`, or 8080 when `PORT` is absent.
- **R2 Bad port.** A `PORT` that is not an integer makes `serve` raise
  `ValueError`.
- **R3 Welcoming.** `welcome(user)` gives `Hello, <user>!`, whatever the user
  string (the empty one included), and reads no environment.

## Where the sides differ

- before: `read_port(env)` (the port as an int, same default and error as R1,
  R2) and `greeting(user)` (the text of R3) are each their own function.
- after: one `setup(env, user)` gives the pair `(port, text)`; it needs both
  inputs, so `serve` passes an empty user and `welcome` an empty environment.
  `setup` raises the same `ValueError` for a bad port.
