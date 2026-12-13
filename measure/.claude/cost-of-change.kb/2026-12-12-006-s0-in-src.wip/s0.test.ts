/**
 * s₀ on the worked examples of its spec, `../formalization.certification.d/s0.spec.md`, each with its sets and its
 * direction, and on the detectors of its unnamed sites.
 */

import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
import { describe, it } from 'node:test';

import { type S0, type Token, recorded, s0, spelled, testsOf } from './s0';
import { withTree } from './trees';

/** s₀ of a package `pkg` of the one module `m.py`, with the tests `tests` (file name to source). */
async function of(source: readonly string[], tests: Readonly<Record<string, string>> = {}): Promise<S0> {
    return s0({ package: 'pkg', modules: { 'm.py': source.join('\n') } }, tests);
}

/** Each site, by its name, to its edit and read sets as `spelled` gives them. */
function sets(result: S0): Record<string, { edit: string[]; read: string[] }> {
    const spell = (tokens: readonly Token[]) => spelled(tokens);
    return Object.fromEntries(result.sites.map((s) => [s.name, { edit: spell(s.edit), read: spell(s.read) }]));
}

const RESTATED = [
    'def price(amount: float) -> float:',
    '    return amount * 1.2',
    '',
    'def refund(amount: float) -> float:',
    '    return amount / 1.2',
];

const NAMED = [
    'VAT = 1.2',
    '',
    'def price(amount: float) -> float:',
    '    return amount * VAT',
    '',
    'def refund(amount: float) -> float:',
    '    return amount / VAT',
];

describe('s0: a rate restated, then named', () => {
    it('is three sites restated: each function, read whole, and the class of the literal, searched', async () => {
        const price = ['m.py:1: def price ( amount : float ) -> float :', 'm.py:2: return amount * 1.2'];
        const refund = ['m.py:4: def refund ( amount : float ) -> float :', 'm.py:5: return amount / 1.2'];
        assert.deepEqual(sets(await of(RESTATED)), {
            'm.price': { edit: [price[0]!], read: price },
            'm.refund': { edit: [refund[0]!], read: refund },
            'literal 1.2': { edit: [price[1]!, refund[1]!], read: [...price, ...refund] },
        });
    });

    it('is the constant, its references read, and each function reading it besides its body', async () => {
        const vat = 'm.py:1: VAT = 1.2';
        const price = ['m.py:3: def price ( amount : float ) -> float :', 'm.py:4: return amount * VAT'];
        const refund = ['m.py:6: def refund ( amount : float ) -> float :', 'm.py:7: return amount / VAT'];
        assert.deepEqual(sets(await of(NAMED)), {
            'm.VAT': { edit: [vat], read: [vat, ...price, ...refund] },
            'm.price': { edit: [price[0]!], read: [vat, ...price] },
            'm.refund': { edit: [refund[0]!], read: [vat, ...refund] },
        });
    });

    it(
        'is lower with the name',
        { todo: 'the spec`s own sets give 88 named against 84 restated: s0.spec.md, to settle' },
        async () => {
            assert.ok((await of(NAMED)).total < (await of(RESTATED)).total);
        },
    );
});

const OTHER = ['', 'def other(n: int) -> int:', '    return n + 2'];

const KEYED = [
    'def load(text: str) -> dict[str, float]:',
    '    row: dict[str, float] = {}',
    '    row["total"] = float(text)',
    '    return row',
    '',
    'def report(row: dict[str, float]) -> str:',
    '    return str(row["total"])',
];

const FIELD = [
    'from dataclasses import dataclass',
    '',
    '@dataclass',
    'class Row:',
    '    total: float',
    '',
    'def load(text: str) -> Row:',
    '    return Row(float(text))',
    '',
    'def report(row: Row) -> str:',
    '    return str(row.total)',
];

describe('s0: a string key', () => {
    it('is one class at two sites: both statements edited, every body read', async () => {
        const { 'key "total"': key } = sets(await of([...KEYED, ...OTHER]));
        assert.deepEqual(key, {
            edit: ['m.py:3: row [ "total" ] = float ( text )', 'm.py:7: return str ( row [ "total" ] )'],
            read: [
                'm.py:1: def load ( text : str ) -> dict [ str , float ] :',
                'm.py:2: row : dict [ str , float ] = { }',
                'm.py:3: row [ "total" ] = float ( text )',
                'm.py:4: return row',
                'm.py:6: def report ( row : dict [ str , float ] ) -> str :',
                'm.py:7: return str ( row [ "total" ] )',
                'm.py:9: def other ( n : int ) -> int :',
                'm.py:10: return n + 2',
            ],
        });
    });

    it('is, as an annotated field, a named site whose references are read, and no search', async () => {
        const { 'm.Row.total': total } = sets(await of([...FIELD, ...OTHER]));
        assert.deepEqual(total, {
            edit: ['m.py:5: total : float'],
            read: [
                'm.py:3: @ dataclass',
                'm.py:4: class Row :',
                'm.py:5: total : float',
                'm.py:10: def report ( row : Row ) -> str :',
                'm.py:11: return str ( row . total )',
            ],
        });
    });

    it('is lower with the dataclass once the package has a third function', async () => {
        assert.ok((await of([...FIELD, ...OTHER])).total < (await of([...KEYED, ...OTHER])).total);
    });
});

describe('s0: a test caps the search', () => {
    const TEST = { 'test_m.py': ['from pkg.m import refund', '', 'def test_refund():', '    assert refund(1.2) == 1.0'].join('\n') };

    it('reads only the bodies holding the sites where a test reaches one', async () => {
        const { 'literal 1.2': capped } = sets(await of([...RESTATED, ...OTHER], TEST));
        assert.deepEqual(capped?.read, [
            'm.py:1: def price ( amount : float ) -> float :',
            'm.py:2: return amount * 1.2',
            'm.py:4: def refund ( amount : float ) -> float :',
            'm.py:5: return amount / 1.2',
        ]);
    });

    it('reads every body where no test reaches one', async () => {
        const { 'literal 1.2': searched } = sets(await of([...RESTATED, ...OTHER]));
        assert.deepEqual(searched?.read.slice(-2), ['m.py:7: def other ( n : int ) -> int :', 'm.py:8: return n + 2']);
    });
});

describe('s0: the sites', () => {
    it('are no literal plainly itself, in an annotation or a docstring, and none of two types', async () => {
        const source = [
            'from typing import Literal',
            'def f(x: Literal["a"], y: int = 0) -> Literal["a"]:',
            '    """Once."""',
            '    return x if y in (0, 1, -1) else ""',
            'def g(x: Literal["a"]) -> str:',
            '    """Once."""',
            '    return "" + str(-1) + str(1.0) + str(b"7") + str(None) + str(True)',
            'def h() -> object:',
            '    return (1, "7", 7, 7.0, True, None)',
        ];
        assert.deepEqual(
            (await of(source)).sites.filter((s) => s.kind !== 'named').map((s) => s.name),
            [],
        );
    });

    it('are a string key where two of its sites are keys: a subscript, a dict key, getattr', async () => {
        const source = [
            'def f(row: dict[str, int], obj: object) -> object:',
            '    return {"id": row["id"]}, getattr(obj, "id"), "name", "name"',
        ];
        assert.deepEqual(
            (await of(source)).sites.filter((s) => s.kind !== 'named').map((s) => [s.kind, s.name, s.edit.length]),
            [
                ['key', 'key "id"', 20],
                ['literal', 'literal "name"', 20],
            ],
        );
    });

    it('are a parallel case analysis: two values in common, or one enum, in different functions', async () => {
        const source = [
            'from enum import Enum',
            'class Color(Enum):',
            '    RED = 1',
            '    BLUE = 2',
            'def label(code: str) -> int:',
            '    if code == "a":',
            '        return 10',
            '    elif code in ("b", "c"):',
            '        return 20',
            '    return 30',
            'def describe(code: str) -> int:',
            '    match code:',
            '        case "a" | "b":',
            '            return 40',
            '        case _:',
            '            return 50',
            'def paint(c: Color) -> int:',
            '    if c is Color.RED:',
            '        return 60',
            '    elif c is Color.BLUE:',
            '        return 70',
            '    return 80',
            'def mix(c: Color) -> int:',
            '    match c:',
            '        case Color.RED:',
            '            return 90',
            '        case Color.BLUE:',
            '            return 100',
            '    return 110',
        ];
        const cases = sets(await of(source));
        assert.deepEqual(cases['cases "a", "b"']?.edit, [
            'm.py:6: if code == "a" :',
            'm.py:8: elif code in ( "b" , "c" ) :',
            'm.py:13: case "a" | "b" :',
        ]);
        assert.deepEqual(cases['cases Color']?.edit, [
            'm.py:18: if c is Color . RED :',
            'm.py:20: elif c is Color . BLUE :',
            'm.py:25: case Color . RED :',
            'm.py:27: case Color . BLUE :',
        ]);
    });

    it("read a named function's references unless every parameter and its return are annotated", async () => {
        const source = [
            'def told(n: int) -> int:',
            '    return n',
            'def untold(n):',
            '    return n',
            'class C:',
            '    def told(self, n: int) -> int:',
            '        return n',
            'def use() -> int:',
            '    return told(2) + untold(3) + C().told(4)',
        ];
        const read = Object.fromEntries((await of(source)).sites.map((s) => [s.name, spelled(s.read)]));
        assert.deepEqual(read['m.told'], ['m.py:1: def told ( n : int ) -> int :', 'm.py:2: return n']);
        assert.deepEqual(read['m.C.told'], ['m.py:6: def told ( self , n : int ) -> int :', 'm.py:7: return n']);
        // and, one level on, the names `use` reads: `told` by its header, `untold` and the class `C` whole
        assert.deepEqual(read['m.untold'], [
            'm.py:1: def told ( n : int ) -> int :',
            'm.py:3: def untold ( n ) :',
            'm.py:4: return n',
            'm.py:5: class C :',
            'm.py:6: def told ( self , n : int ) -> int :',
            'm.py:7: return n',
            'm.py:8: def use ( ) -> int :',
            'm.py:9: return told ( 2 ) + untold ( 3 ) + C ( ) . told ( 4 )',
        ]);
    });
});

describe('s0, on each case of test/examples/, against its recorded s0.json', () => {
    const examples = path.resolve(__dirname, '../test/examples');
    const cases = (fs.readdirSync(examples, { recursive: true, encoding: 'utf8' }) as string[])
        .filter((file) => path.basename(file) === 's0.json')
        .map((file) => path.dirname(file))
        .sort();

    it('finds the cases', () => {
        assert.ok(cases.length, examples);
    });

    for (const name of cases) {
        it(name, async () => {
            const dir = path.join(examples, name);
            const expected = JSON.parse(fs.readFileSync(path.join(dir, 's0.json'), 'utf8')) as { error?: string }[];
            const given = withTree(path.join(dir, 'pkg'), examples, async (sources, config) =>
                recorded(await s0(sources, testsOf(dir), config)),
            );
            if (expected[0]?.error !== undefined) {
                const [kind] = expected[0].error.split(':');
                await assert.rejects(given, (error: Error) => error.name === kind, expected[0].error);
            } else {
                assert.deepEqual(await given, expected);
            }
        });
    }
});
