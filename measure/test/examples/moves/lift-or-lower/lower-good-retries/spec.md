# Fetching users, orders and invoices with retries

Requirements any acceptable variant meets, whatever its internals. A `Client`
is built from a `send` function that takes a path and gives the body or raises.
`get_user`, `get_order` and `get_invoice` take a client and an id.

- **R1 Paths.** `get_user(client, 7)` asks for `/users/7`, `get_order` for
  `/orders/<id>`, `get_invoice` for `/invoices/<id>`, and each gives the body.
- **R2 Retry.** A `TimeoutError` from `send` is retried: the request is sent up
  to 3 times in all, and the first body that comes back is the answer.
- **R3 Give up.** When all 3 sends time out, the call raises `TimeoutError`
  whose one argument is the path (`"/users/7"`).
- **R4 Other errors.** Any other exception from `send` is raised at once,
  after one send, not retried.
- **R5 No retry on success.** A send that succeeds is the only one.

## Where the sides differ

- before: `Client.get(path)` is a single send: a `TimeoutError` or any other
  exception from `send` goes straight out. The retrying is done by each of the
  three functions, with the count fixed at 3.
- after: `Client.get(path)` does the retrying and raising of R2 and R3 itself,
  `attempts` times (`Client(send, attempts=3)`, 3 by default); the three
  functions only name the path.
