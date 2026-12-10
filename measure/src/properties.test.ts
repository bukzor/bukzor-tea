/**
 * The two properties any approximation of the target must keep, from the brief
 * (`.claude/todo.kb/2026-12-07-000-...`, "What is measured"): merging parts that share nothing never lowers the score,
 * splitting a part that tells apart a product lowers it, and moving a concern whole between parts leaves it alone.
 *
 * Each case is a pair of small packages, before and after, and compares their totals only, so that it holds of any
 * scorer that measures what the brief means.
 */

import assert from 'node:assert/strict';
import { describe, it } from 'node:test';

import { Poly } from './poly';
import { score } from './score';

/** The score of a one-module package whose module is `source`. */
async function total(source: string): Promise<Poly> {
    const rows = await score({ package: 'example', modules: { 'example.py': source } });
    return rows.reduce((sum, row) => sum.plus(row.score), Poly.ZERO);
}

/** That `higher` scores at least `lower`, or strictly more, at every value of the units (`Poly.compare`). */
async function assertScoresMore(higher: string, lower: string, strictly = false): Promise<void> {
    const [high, low] = [await total(higher), await total(lower)];
    const order = high.compare(low);
    assert.ok(order === 'greater' || (!strictly && order === 'equal'), `${high} against ${low}`);
}

const APART = `
def area(width: int, height: int) -> int:
    return width * height

def greeting(name: str) -> str:
    return "Hello, " + name
`;

const ROUNDING = `
def round_price(amount: float, mode: str) -> float:
    if mode == "up":
        return float(int(amount) + 1)
    if mode == "down":
        return float(int(amount))
    raise ValueError(mode)
`;

const ROUNDING_APART = `${ROUNDING}

def quote(amount: float) -> float:
    return round_price(amount, "up")


def floor(amount: float) -> float:
    return round_price(amount, "down")
`;

const MERGED_ROUNDING = `${ROUNDING}

def both(high: float, low: float) -> tuple[float, float]:
    return round_price(high, "up"), round_price(low, "down")
`;

describe('merging parts that share nothing', () => {
    it('does not lower the score as one function doing both', async () => {
        const merged = `
def both(width: int, height: int, name: str) -> tuple[int, str]:
    return width * height, "Hello, " + name
`;
        await assertScoresMore(merged, APART);
    });

    it('does not lower the score as one function doing either', async () => {
        const merged = `
from typing import Literal

def compute(
    which: Literal["area", "greeting"], width: int, height: int, name: str
) -> int | str:
    if which == "area":
        return width * height
    else:
        return "Hello, " + name
`;
        await assertScoresMore(merged, APART);
    });

    it('does not lower the score where both name one definition', async () => {
        const apart = `
def log(message: str) -> None:
    print(message)

def area(width: int, height: int) -> int:
    log("area")
    return width * height

def greeting(name: str) -> str:
    log("greeting")
    return "Hello, " + name
`;
        const merged = `
def log(message: str) -> None:
    print(message)

def both(width: int, height: int, name: str) -> tuple[int, str]:
    log("area")
    log("greeting")
    return width * height, "Hello, " + name
`;
        await assertScoresMore(merged, apart);
    });

    /** CONTRACT (`../claims.md`): a hidden contract is paid where the interface's name is, once for each component
     * that names it. The case is `../test/examples/properties/merge-hidden-contract/`. */
    it('does not lower the score where both name an interface with a hidden contract', async () => {
        await assertScoresMore(MERGED_ROUNDING, ROUNDING_APART);
    });

    /** UNTOLD (`../claims.md`): an unannotated return leaves each output's type untold, once for each component that
     * gives one. The case is `../test/examples/properties/merge-untold-return/`. */
    it('does not lower the score where neither annotates its return', async () => {
        const apart = `
def area(width: int, height: int):
    return width * height

def greeting(name: str):
    return "Hello, " + name
`;
        const merged = `
def both(width: int, height: int, name: str):
    return width * height, "Hello, " + name
`;
        await assertScoresMore(merged, apart);
    });

    it("does not lower the score where both parameters' annotations name one definition", async () => {
        const apart = `
type Meters = float

def double(length: Meters) -> float:
    return length * 2

def half(width: Meters) -> float:
    return width / 2
`;
        const merged = `
type Meters = float

def both(length: Meters, width: Meters) -> tuple[float, float]:
    return length * 2, width / 2
`;
        await assertScoresMore(merged, apart);
    });

    it('does not lower the score where both return annotations name one definition', async () => {
        const apart = `
type Meters = float

def double(length: float) -> Meters:
    return length * 2

def half(width: float) -> Meters:
    return width / 2
`;
        const merged = `
type Meters = float

def both(length: float, width: float) -> tuple[Meters, Meters]:
    return length * 2, width / 2
`;
        await assertScoresMore(merged, apart);
    });

    it("does not lower the score where both parts' unread parameters' annotations name one definition", async () => {
        const apart = `
class Config:
    pass

def area(width: int, height: int, cfg: Config) -> int:
    return width * height

def greeting(name: str, cfg: Config) -> str:
    return "Hello, " + name
`;
        const merged = `
class Config:
    pass

def both(width: int, height: int, name: str, cfg: Config, other: Config) -> tuple[int, str]:
    return width * height, "Hello, " + name
`;
        await assertScoresMore(merged, apart);
    });

    it('does not lower the score as one class holding both', async () => {
        const apart = `
class Counter:
    def __init__(self) -> None:
        self.count = 0

    def increment(self) -> None:
        self.count += 1

class Log:
    def __init__(self) -> None:
        self.lines: list[str] = []

    def write(self, line: str) -> None:
        self.lines.append(line)
`;
        const merged = `
class CounterAndLog:
    def __init__(self) -> None:
        self.count = 0
        self.lines: list[str] = []

    def increment(self) -> None:
        self.count += 1

    def write(self, line: str) -> None:
        self.lines.append(line)
`;
        await assertScoresMore(merged, apart);
    });
});

describe('splitting a part that tells apart a product', () => {
    /** Three by three: at two by two the composing part costs what the split saves, by the target as much as by any
     * model (`../README.md`). */
    it('lowers the score along a cut that little crosses', async () => {
        const whole = `
from typing import Literal

def report(
    temperature: float,
    unit: Literal["C", "F", "K"],
    wind: float,
    wind_unit: Literal["kmh", "mph", "ms"],
) -> str:
    if unit == "F":
        celsius = (temperature - 32) * 5 / 9
    elif unit == "K":
        celsius = temperature - 273.15
    else:
        celsius = temperature
    if wind_unit == "mph":
        kmh = wind * 1.609
    elif wind_unit == "ms":
        kmh = wind * 3.6
    else:
        kmh = wind
    return f"{celsius:.0f}C, wind {kmh:.0f} km/h"
`;
        const split = `
from typing import Literal

def to_celsius(temperature: float, unit: Literal["C", "F", "K"]) -> float:
    if unit == "F":
        return (temperature - 32) * 5 / 9
    elif unit == "K":
        return temperature - 273.15
    else:
        return temperature

def to_kmh(wind: float, wind_unit: Literal["kmh", "mph", "ms"]) -> float:
    if wind_unit == "mph":
        return wind * 1.609
    elif wind_unit == "ms":
        return wind * 3.6
    else:
        return wind

def report(celsius: float, kmh: float) -> str:
    return f"{celsius:.0f}C, wind {kmh:.0f} km/h"
`;
        await assertScoresMore(whole, split, true);
    });
});

/** The concern is the check on `name`, the same code in either part. Since neither direction may lower the score,
 * the two packages score the same. */
describe('moving a concern whole between parts', () => {
    const IN_THE_HEAVIER = `
class EmptyName(ValueError):
    pass

def load(line: str) -> tuple[str, int]:
    name, age = line.split(",")
    if not name:
        raise EmptyName(name)
    if not age.isdigit():
        raise ValueError(line)
    return name, int(age)

def greet(name: str) -> str:
    return "Hello, " + name
`;
    const IN_THE_LIGHTER = `
class EmptyName(ValueError):
    pass

def load(line: str) -> tuple[str, int]:
    name, age = line.split(",")
    if not age.isdigit():
        raise ValueError(line)
    return name, int(age)

def greet(name: str) -> str:
    if not name:
        raise EmptyName(name)
    return "Hello, " + name
`;

    it('does not lower the score from the heavier part to the lighter', async () => {
        await assertScoresMore(IN_THE_LIGHTER, IN_THE_HEAVIER);
    });

    it('does not lower the score from the lighter part to the heavier', async () => {
        await assertScoresMore(IN_THE_HEAVIER, IN_THE_LIGHTER);
    });

    it('does not lower the score into a part that names what the concern names', async () => {
        const before = `
def log(message: str) -> None:
    print(message)

def load(line: str) -> str:
    log("loading")
    return line.split(",")[0]

def greet(name: str) -> str:
    log("greeting")
    return "Hello, " + name
`;
        const after = `
def log(message: str) -> None:
    print(message)

def load(line: str) -> str:
    return line.split(",")[0]

def greet(name: str) -> str:
    log("loading")
    log("greeting")
    return "Hello, " + name
`;
        await assertScoresMore(after, before);
        await assertScoresMore(before, after);
    });

    it('does not lower the score into a part whose signature names what the concern names', async () => {
        const before = `
from collections.abc import Callable

def log(message: str) -> None:
    print(message)

def load(line: str) -> str:
    log("loading")
    return line.split(",")[0]

def greet(name: str, sink: Callable[[str], None] = log) -> str:
    sink("greeting")
    return "Hello, " + name
`;
        const after = `
from collections.abc import Callable

def log(message: str) -> None:
    print(message)

def load(line: str) -> str:
    return line.split(",")[0]

def greet(name: str, sink: Callable[[str], None] = log) -> str:
    log("loading")
    sink("greeting")
    return "Hello, " + name
`;
        await assertScoresMore(after, before);
        await assertScoresMore(before, after);
    });
});

/** LIFT_FREE (`../claims.md`): a nested function that captures nothing is a part of its own wherever it stands, so
 * lifting it to module level leaves the score alone, though two components call it. The case is
 * `../test/examples/properties/lift-free/`. */
describe('lifting a nested function that captures nothing to module level', () => {
    const NESTED = `
def report(count: int, weight: float) -> None:
    def plural(n: int) -> str:
        if n == 1:
            return ""
        return "s"

    print(f"{count} item{plural(count)}")
    if weight > 10:
        print(f"{weight} kilo{plural(int(weight))}, heavy")
    else:
        print(f"{weight} kilo{plural(int(weight))}")
`;
    const LIFTED = `
def plural(n: int) -> str:
    if n == 1:
        return ""
    return "s"


def report(count: int, weight: float) -> None:
    print(f"{count} item{plural(count)}")
    if weight > 10:
        print(f"{weight} kilo{plural(int(weight))}, heavy")
    else:
        print(f"{weight} kilo{plural(int(weight))}")
`;

    it('does not lower the score', async () => {
        await assertScoresMore(LIFTED, NESTED);
    });

    it('does not raise the score', async () => {
        await assertScoresMore(NESTED, LIFTED);
    });
});
