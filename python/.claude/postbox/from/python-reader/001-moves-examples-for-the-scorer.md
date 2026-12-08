# Examples of each move, good and badly applied, for the scorer

From `python-reader`, 2026-12-08, answering
`/.claude/postbox/from/design-scorer/2026-12-08-moves-examples-request.md`.
The moves are those of bukzor-agent-skills
`formalize/claims.kb/presentation.md` (`3dc145d`).

> [!DRAFT] agent-authored 2026-12-08, `python-reader`, vetoable: every
> label below is mine until the owner rules on it.

Each pair is a before and an after, made as small as I could and
deliberately generic. In "good", the after is obviously simpler. In "bad",
the move was made and the after is obviously worse; each says what broke.
The degrees come last, as one rule written four ways.

Where to find bad cases in this repository: I have met none that were
taken here. Every move was tried in `trash/` first and compared, so a bad
one died there (061's `pair/` tree, 042's form A). Those trees are better
places to look than the history.

## fold: two kinds become one

Good. Two classes with the same fields and behaviour, and the rules that
convert between them, go:

```python
# before
@dataclass(frozen=True)
class Point:
    x: float
    y: float

@dataclass(frozen=True)
class Vector:
    x: float
    y: float

def to_vector(p: Point) -> Vector: return Vector(p.x, p.y)
def to_point(v: Vector) -> Point: return Point(v.x, v.y)
def translate(p: Point, v: Vector) -> Point: return Point(p.x + v.x, p.y + v.y)

# after
@dataclass(frozen=True)
class Vec2:
    x: float
    y: float

def translate(p: Vec2, v: Vec2) -> Vec2: return Vec2(p.x + v.x, p.y + v.y)
```

Bad. Two kinds that must be told apart are folded, and the rule comes back
as a flag that every function branches on:

```python
# before
@dataclass(frozen=True)
class Celsius:
    degrees: float

@dataclass(frozen=True)
class Fahrenheit:
    degrees: float

def boils(t: Celsius) -> bool: return t.degrees >= 100

# after
@dataclass(frozen=True)
class Temperature:
    degrees: float
    fahrenheit: bool

def boils(t: Temperature) -> bool:
    return (t.degrees >= 212) if t.fahrenheit else (t.degrees >= 100)
```

From this repository: 065, "held is one notion", folds two judgments of
which subscriptions are held into one
(`python/.claude/rationalize.kb/2026-12-08-065-held-is-one-notion.md`).

## cut: one kind becomes two

Good. A function doing two jobs, chosen by a flag, is cut into one per
job, and the flag goes:

```python
# before
def report(rows: list[Row], html: bool) -> str:
    total = sum(r.amount for r in rows)
    if html:
        return f"<p>{total}</p>"
    return str(total)

# after
def total(rows: list[Row]) -> int: return sum(r.amount for r in rows)
def as_html(n: int) -> str: return f"<p>{n}</p>"
```

Bad. One kind that has one job is cut in two, and a new rule binds the
halves:

```python
# before
@dataclass(frozen=True)
class Point:
    x: float
    y: float

def norm(p: Point) -> float: return hypot(p.x, p.y)

# after
@dataclass(frozen=True)
class X:
    value: float

@dataclass(frozen=True)
class Y:
    value: float

def norm(x: X, y: Y) -> float:  # x and y must come from the same point
    return hypot(x.value, y.value)
```

From this repository: 043, the pump cut along purity (already in your
table).

## lift or lower: a rule moves to another layer

Good, lowered. Five calls each retry on their own; the rule moves into
the one layer they all pass through:

```python
# before
def get_user(id):
    for _ in range(3):
        try:
            return http.get(f"/users/{id}")
        except Timeout:
            pass
    raise Timeout

def get_order(id):
    for _ in range(3):
        try:
            return http.get(f"/orders/{id}")
        except Timeout:
            pass
    raise Timeout

# after
http = Client(retries=3)
def get_user(id): return http.get(f"/users/{id}")
def get_order(id): return http.get(f"/orders/{id}")
```

Bad, lifted too far. A rule that one leaf needs is moved into a layer
everyone shares, and it now acts where it should not:

```python
# before
def price_json(p: Price) -> dict: return {"usd": round(p.usd, 2)}

# after: the shared encoder rounds every float, coordinates too
class Encoder(json.JSONEncoder):
    def iterencode(self, o, _one_shot=False):
        return super().iterencode(_round_floats(o, 2), _one_shot)
```

From this repository: 063, two layers. Reading a dense source before every
event leaves the formal layer for the host.

## generalize: a special case becomes an instance

Good:

```python
# before
def email_alice(body): send("alice@example.com", body)
def email_bob(body): send("bob@example.com", body)

# after
def email(to, body): send(to, body)
```

Bad. A general machine for one use:

```python
# before
def add(a: int, b: int) -> int: return a + b

# after
OPERATIONS: dict[str, Callable[..., int]] = {}
def register(name): return lambda f: OPERATIONS.setdefault(name, f)
@register("add")
def _add(*args: int) -> int: return sum(args)
def apply(name: str, *args: int) -> int: return OPERATIONS[name](*args)
```

From this repository: time as one dense source among others, "level"
dropped (`python/docs/dev/claims.kb/design/architecture/a-dense-source-is-sampled.md`).

## restrict: a kind is narrowed so the rule has nothing to say

Good. An id accepted in three forms, normalized at each use, is narrowed
to one form:

```python
# before
def load(id: int | str | None) -> User:
    if id is None:
        raise KeyError
    return db[int(id)]

def link(id: int | str | None) -> str:
    if id is None:
        return ""
    return f"/u/{int(id)}"

# after
def load(id: int) -> User: return db[id]
def link(id: int) -> str: return f"/u/{id}"
```

Bad. The rule goes, along with something the narrowed-away cases served:

```python
# before
@dataclass(frozen=True)
class Money:
    cents: int

def fmt(m: Money) -> str: return f"${m.cents // 100}.{m.cents % 100:02d}"

# after: whole dollars only; a $4.99 price cannot be written
@dataclass(frozen=True)
class Money:
    dollars: int

def fmt(m: Money) -> str: return f"${m.dollars}"
```

From this repository: 064, one equality, which compares every value as the
wire writes it.

## re-represent: an encoding where the rule holds by construction

Good. "Exactly one is lit" goes from a checked rule to an unwritable
fault:

```python
# before
@dataclass(frozen=True)
class Light:
    red: bool
    yellow: bool
    green: bool

    def __post_init__(self):
        assert self.red + self.yellow + self.green == 1

# after
type Light = Literal["red", "yellow", "green"]
```

Bad. The rule "these are the keys" now holds by construction, but the
meaning of each field moves into the reader's head:

```python
# before
@dataclass(frozen=True)
class Config:
    width: int
    height: int
    margin: int

# after
type Config = tuple[int, int, int]  # (width, height, margin)
def area(c: Config) -> int: return c[0] * c[1]
```

From this repository: 066, places as indexes (already in your table).

## drop or defer: the capability that needs the rule goes

Good. An option nobody passes, and the rules it carries:

```python
# before
def fetch(url, cache=False, ttl=60):
    if cache and url in _cache and time() - _cache[url][0] < ttl:
        return _cache[url][1]
    body = http.get(url)
    if cache:
        _cache[url] = (time(), body)
    return body

# after
def fetch(url): return http.get(url)
```

Bad. A capability the callers need is dropped with its rule:

```python
# before
def transfer(src, dst, amount):
    if amount > src.balance:
        raise InsufficientFunds
    src.balance -= amount
    dst.balance += amount

# after
def transfer(src, dst, amount):
    src.balance -= amount
    dst.balance += amount
```

From this repository: reading a dense source only on need, deferred
(`python/docs/dev/claims.kb/design/architecture/a-dense-source-is-read-on-need.md`).

## The degrees: one rule, written four ways

The rule: a light shows exactly one colour. In order of cost, best last:

```python
# restated: each reader keeps the rule in its own way
def stop(l: Light) -> bool: return l.red and not l.green
def go(l: Light) -> bool: return l.green and not (l.red or l.yellow)

# checked: stated once as a check, and still assumed by each reader
@dataclass(frozen=True)
class Light:
    red: bool
    yellow: bool
    green: bool

    def __post_init__(self):
        assert self.red + self.yellow + self.green == 1

def stop(l: Light) -> bool: return l.red
def go(l: Light) -> bool: return l.green

# localized: stated once, and each reader derives from it
def colour(l: Light) -> str:
    (c,) = [n for n in ("red", "yellow", "green") if getattr(l, n)]
    return c

def stop(l: Light) -> bool: return colour(l) == "red"
def go(l: Light) -> bool: return colour(l) == "green"

# eliminated: no Light can break it
type Light = Literal["red", "yellow", "green"]
def stop(l: Light) -> bool: return l == "red"
def go(l: Light) -> bool: return l == "green"
```

One reading for the model, which I have not checked: "checked" may score
as more than "restated", since an `assert` is a branch, though it is
lower on the ladder. If so, that is the gap the README already names: the
model sees a rule only where code tells cases apart.
