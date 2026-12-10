import assert from 'node:assert/strict';
import { describe, it } from 'node:test';

import { parts } from './parts';
import { checkPackage } from './program';
import { width } from './widths';

/** The parts of a one-module package `m`, with the checker, while `use` runs. */
async function withParts<T>(source: string, use: (found: ReturnType<typeof parts>, checked: Checked) => T): Promise<T> {
    const checked = await checkPackage({ package: 'pkg', modules: { 'm.py': source } });
    try {
        return use(parts(checked), checked);
    } finally {
        checked.dispose();
    }
}

type Checked = Awaited<ReturnType<typeof checkPackage>>;

/** Each function's hidden contract, printed, by its name; `0` where it has none. */
async function contractsOf(source: string): Promise<Record<string, string>> {
    return withParts(source, (found) =>
        Object.fromEntries(
            found.map((p) => [
                p.qualname.slice(p.qualname.lastIndexOf('.') + 1),
                String(p.contracts?.get(p.qualname) ?? 0),
            ]),
        ),
    );
}

describe('width: WIDTH_TABLE and UNIT_WIDTHS', () => {
    it("prices each parameter's declared type", async () => {
        const source = [
            'from dataclasses import dataclass',
            'from enum import Enum',
            'from typing import Literal',
            'class Colour(Enum):',
            '    RED = 1',
            '    GREEN = 2',
            '    BLUE = 3',
            '    GREY = 4',
            '@dataclass',
            'class Point:',
            '    x: float',
            '    on: bool',
            'def f[T](a: int, b: str, c: float, d: bool | None, e: Literal["x", "y", "z"], g: list[str],',
            '         h: tuple[int, str], i: Colour, j: Point, k: str | None, l: T, m: object, n) -> None: ...',
        ].join('\n');
        const widths = await withParts(source, (found, checked) => {
            const modules = new Set(checked.modules.map((m) => m.uri.key));
            const f = found.find((p) => p.qualname === 'm.f')!;
            return Object.fromEntries(
                f.node.d.params.map((param) => {
                    const type = checked.evaluator.getType(param.d.name!)!;
                    const w = width(type, checked.evaluator, (cls) => modules.has(cls.shared.fileUri.key));
                    return [param.d.name!.d.value, w === undefined ? 'cap' : String(w)];
                }),
            );
        });
        assert.deepEqual(widths, {
            a: 'bits(int)',
            b: '7 len(str)',
            c: '64',
            d: String(Math.round(Math.log2(3) * 100) / 100),
            e: String(Math.round(Math.log2(3) * 100) / 100),
            g: '7 len(list)·len(str)',
            h: 'bits(int) + 7 len(str)',
            i: '2',
            j: '65',
            k: '7 len(str)',
            l: '0',
            m: 'cap',
            n: 'cap',
        });
    });
});

describe('contracts: what a parameter accepts, against what it declares (ACCEPTED_FOUND, CONTRACT)', () => {
    it('finds the values accepted by equality tests before a raise', async () => {
        const found = await contractsOf(
            [
                'def f(mode: str) -> int:',
                '    if mode == "a":',
                '        return 1',
                '    if mode == "b":',
                '        return 2',
                '    raise ValueError(mode)',
            ].join('\n'),
        );
        assert.equal(found['f'], '7 len(str) - 1');
    });

    it('finds the values accepted by the literal cases of a match whose wildcard raises', async () => {
        const found = await contractsOf(
            [
                'def f(n: int) -> str:',
                '    match n:',
                '        case 1 | 2:',
                '            return "low"',
                '        case 3:',
                '            return "high"',
                '        case _:',
                '            raise ValueError(n)',
            ].join('\n'),
        );
        assert.equal(found['f'], 'bits(int) - 1.58');
    });

    it('finds the values accepted by an assert of membership', async () => {
        const found = await contractsOf(['def f(n: int) -> int:', '    assert n in (0, 1)', '    return n'].join('\n'));
        assert.equal(found['f'], 'bits(int) - 1');
    });

    it('prices a finite declared type by its count, and never below 0', async () => {
        const found = await contractsOf(
            [
                'from typing import Literal',
                'def f(k: Literal["a", "b", "c", "d"]) -> None:',
                '    if k != "a":',
                '        raise ValueError(k)',
                'def g(k: Literal["a"]) -> None:',
                '    if k == "a" or k == "b":',
                '        return',
                '    raise ValueError(k)',
            ].join('\n'),
        );
        assert.deepEqual(found, { f: '2', g: '0' });
    });

    it('prices an unannotated parameter at the cap, the largest declared width', async () => {
        const found = await contractsOf(
            [
                'def f(s: str, n: int) -> None: ...',
                'def g(mode) -> None:',
                '    if mode == "a":',
                '        return',
                '    raise ValueError(mode)',
            ].join('\n'),
        );
        assert.equal(found['g'], 'bits(int) + 7 len(str)');
    });

    it('finds no contract where every value reaches no raise, or fewer cannot be counted', async () => {
        const found = await contractsOf(
            [
                'HANDLERS = {"a": 1, "b": 2}',
                'def no_raise(mode: str) -> int:',
                '    return 1 if mode == "a" else 2',
                'def none_rejected(n: int | None) -> int:',
                '    if n is None:',
                '        raise ValueError(n)',
                '    return n',
                'def caught(mode: str) -> int:',
                '    try:',
                '        if mode != "a":',
                '            raise ValueError(mode)',
                '    except ValueError:',
                '        pass',
                '    return 1',
                'def reassigned(mode: str) -> str:',
                '    mode = mode.strip()',
                '    if mode == "a":',
                '        return mode',
                '    raise ValueError(mode)',
                'def looked_up(name: str) -> int:',
                '    return HANDLERS[name]',
                'def by_length(s: str) -> str:',
                '    if len(s) > 3:',
                '        raise ValueError(s)',
                '    return s',
            ].join('\n'),
        );
        assert.deepEqual(found, {
            no_raise: '0',
            none_rejected: '0',
            caught: '0',
            reassigned: '0',
            looked_up: '0',
            by_length: '0',
        });
    });
});
