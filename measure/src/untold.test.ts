import assert from 'node:assert/strict';
import { describe, it } from 'node:test';

import { parts } from './parts';
import { checkPackage } from './program';

/** Each part's untold facts (`Part.untold`), as their descriptions sorted, by the part's qualname less its module;
 * a part with none is left out. */
async function untoldOf(source: string): Promise<Record<string, string[]>> {
    const checked = await checkPackage({ package: 'pkg', modules: { 'm.py': source } });
    try {
        return Object.fromEntries(
            parts(checked)
                .map((p) => [p.qualname.slice('m.'.length), (p.untold ?? []).map((u) => u.what).sort()] as const)
                .filter(([, what]) => what.length),
        );
    } finally {
        checked.dispose();
    }
}

describe('untold: a type', () => {
    it('is each parameter the checker knows no type for, and each output of a function with no return annotation', async () => {
        const source = [
            'def f(a, b: int, c=0, *rest):',
            '    return a',
            'def g(self_like: int, flag: bool):',
            '    if flag:',
            '        return 1',
            '    print(self_like)',
            'def h(x: int) -> int:',
            '    return x',
            'class C:',
            '    def m(self) -> None:',
            '        pass',
        ].join('\n');
        assert.deepEqual(await untoldOf(source), {
            f: ['return', 'type a', 'type rest'],
            g: ['return'],
        });
    });

    it('is each output of a split tuple', async () => {
        const source = ['def both(a: int, b: str):', '    return a * 2, b + "!"'].join('\n');
        assert.deepEqual(await untoldOf(source), { both: ['return', 'return'] });
    });

    it("is a lambda's parameter only where nothing tells its type", async () => {
        const source = [
            'from collections.abc import Callable',
            'told: Callable[[int], int] = lambda n: n + 1',
            'untold = lambda n: n + 1',
        ].join('\n');
        assert.deepEqual(await untoldOf(source), { '<lambda>': ['type n'] });
    });
});

describe('untold: a meaning', () => {
    it('is a constant tested against a value whose type does not tell it, but 0 and 1', async () => {
        const source = [
            'from typing import Literal',
            'def label(status: int) -> str:',
            '    match status:',
            '        case 2:',
            '            return "waiting"',
            '        case 3:',
            '            return "shipped"',
            '        case _:',
            '            raise ValueError(status)',
            'def can_cancel(status: int) -> bool:',
            '    return status == 2 or status == 1',
            'def go(light: Literal["red", "green"]) -> bool:',
            '    return light == "green" or light in ("red",)',
        ].join('\n');
        assert.deepEqual(await untoldOf(source), {
            label: ['literal 2', 'literal 3'],
            can_cancel: ['literal 2'],
        });
    });

    it('is a constant restated, each place, but 0, 1 and the empty string, and a definition', async () => {
        const source = [
            'LIMIT = 60',
            'def gross(net: float) -> float:',
            '    return net * (1 + 0.2)',
            'def vat(net: float) -> float:',
            '    return net * 0.2 + 0 * LIMIT',
            'def short(text: str, cap: int = 60) -> str:',
            '    """A docstring, restated."""',
            '    width = 60',
            '    return text[:width] + "" + "..."',
            'def shorter(text: str, cap: int = 60) -> str:',
            '    """A docstring, restated."""',
            '    return text[:57] + "" + "..." + str(1)',
        ].join('\n');
        assert.deepEqual(await untoldOf(source), {
            gross: ['literal 0.2'],
            vat: ['literal 0.2'],
            short: ['literal "..."'],
            shorter: ['literal "..."'],
        });
    });

    it('is no constant whose expected type tells it', async () => {
        const source = [
            'from typing import Literal',
            'type Mode = Literal["up", "down"]',
            'def round_price(amount: float, mode: Mode) -> float:',
            '    return amount if mode == "up" else -amount',
            'def quote(amount: float) -> float:',
            '    return round_price(amount, "up")',
            'def floor(amount: float) -> Mode:',
            '    return "up" if amount > 0 else "down"',
        ].join('\n');
        assert.deepEqual(await untoldOf(source), {});
    });

    it('is a constant position in a fixed-length tuple, each place, and the position no meaning', async () => {
        const source = [
            'def area(page: tuple[int, int, int]) -> int:',
            '    return page[0] * page[1] - page[2] - page[2]',
        ].join('\n');
        assert.deepEqual(await untoldOf(source), { area: ['index', 'index', 'index', 'index'] });
    });

    it('is a tuple unpacked from a value not written in place, once a site', async () => {
        const source = [
            'def pair() -> tuple[int, str]:',
            '    return 1, "a"',
            'def f(d: dict[str, int], a: int, b: int) -> int:',
            '    x, _ = pair()',
            '    y, z = a, b',
            '    w, _ = [n + 1 for n in pair()[:1]]',
            '    for k, v in d.items():',
            '        y += v',
            '    return w + x + y + z + sum(n for _, n in d.items())',
        ].join('\n');
        assert.deepEqual(await untoldOf(source), { f: ['unpack', 'unpack', 'unpack', 'unpack'] });
    });
});

describe('untold: a choice or a destination', () => {
    it('is a product with a truth value, a case chosen by arithmetic', async () => {
        const source = [
            'def discount(total: float, member: bool) -> float:',
            '    return total * (1 - 0.1 * (total > 100) - 0.05 * member)',
            'def one(red: bool, green: bool) -> bool:',
            '    return red + green == 1',
        ].join('\n');
        assert.deepEqual(await untoldOf(source), { discount: ['arith', 'arith'] });
    });

    it("is a lookup by a computed key in a module's table, or a call of what a lookup found", async () => {
        const source = [
            'from collections.abc import Callable',
            'UNITS = {"s": 1, "m": 60}',
            'HANDLERS: dict[str, Callable[[int], int]] = {}',
            'def seconds(n: int, unit: str) -> int:',
            '    return n * UNITS[unit] + UNITS["s"]',
            'def handle(name: str, x: int) -> int:',
            '    HANDLERS[name] = abs',
            '    return HANDLERS[name](x)',
            'def export(fmt: str, x: int) -> int:',
            '    return globals()[f"to_{fmt}"](x)',
            'class Cache:',
            '    def __init__(self) -> None:',
            '        self.held: dict[str, int] = {}',
            '    def get(self, key: str) -> int:',
            '        return self.held[key]',
        ].join('\n');
        assert.deepEqual(await untoldOf(source), {
            seconds: ['choice', 'literal "s"'],
            handle: ['choice'],
            export: ['choice'],
        });
    });
});
