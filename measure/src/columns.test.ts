import assert from 'node:assert/strict';
import { describe, it } from 'node:test';

import { ParseTreeWalker } from '#pyright/analyzer/parseTreeWalker';
import { type FunctionNode, type NameNode, ParseNodeType } from '#pyright/parser/parseNodes';

import { UNTOLD_PRICE, branches, lookups, names, objects, paths, row, selfReads, selfWrites } from './columns';
import { type Component, components } from './components';
import type { Part } from './part';
import { Poly } from './poly';
import { score } from './score';
import { parseModule } from './testing';

/** The first function in `source`, naming each of `named` (`m.g`) wherever a name `g` stands in it, and looking up
 * each of `looked` (`builtins.len`) wherever a name `len` stands in it. */
function part(source: string, named: Iterable<string> = [], looked: Iterable<string> = []): Part {
    const node = parseModule(source).d.statements[0];
    assert.equal(node?.nodeType, ParseNodeType.Function, source);
    const byLastName = (qualnames: Iterable<string>) =>
        new Map([...qualnames].map((q) => [q.slice(q.lastIndexOf('.') + 1), q]));
    const [byName, byLookup] = [byLastName(named), byLastName(looked)];
    const references = new Map<NameNode, ReadonlySet<string>>();
    const lookups = new Map<NameNode, ReadonlySet<string>>();
    new (class extends ParseTreeWalker {
        override visitName(name: NameNode): boolean {
            if (name === (node as FunctionNode).d.name) return true;
            const [definition, lookup] = [byName.get(name.d.value), byLookup.get(name.d.value)];
            if (definition !== undefined) references.set(name, new Set([definition]));
            if (lookup !== undefined) lookups.set(name, new Set([lookup]));
            return true;
        }
    })().walk(node as FunctionNode);
    return { qualname: 'm.f', node: node as FunctionNode, names: new Set(byName.values()), references, lookups };
}

/** The column's value on the one component of the first function in `source`. */
function one(column: (component: Component) => number, source: string): number {
    const all = components(part(source).node);
    assert.equal(all.length, 1, source);
    return column(all[0]!);
}

/** The paths of the one component of a function with `body`. */
function pathsOf(body: string): number {
    return one(paths, 'def f(a, b, c):\n' + body);
}

describe('paths', () => {
    it('is one through straight code', () => {
        assert.equal(pathsOf(' x = a\n return x'), 1);
    });

    it('multiplies branches that both continue', () => {
        assert.equal(pathsOf(' if a: x = 1\n if b: x = 2\n return x'), 4);
    });

    it('adds the arms of an if', () => {
        assert.equal(pathsOf(' if a: x = 1\n elif b: x = 2\n else: x = 3\n return x'), 3);
    });

    it('adds an exit to what continues', () => {
        assert.equal(pathsOf(' if a: raise E\n return a'), 2);
    });

    it('takes an assert as a guard: if not its test, raise', () => {
        assert.equal(pathsOf(' if a: g(b)\n assert b\n if c: h(b)'), 2 * 1 * 2 + 2);
        assert.equal(pathsOf(' assert a or b, g(1 if c else 2)\n h()'), 2 + 1 * 2);
    });

    it('weights an exit by the paths that reach it', () => {
        assert.equal(pathsOf(' if a: x = 1\n if b: raise E(x)\n return x'), 4);
    });

    it('counts the arms of a match and its fall-through', () => {
        assert.equal(pathsOf(' match a:\n  case 1: x = 1\n  case 2: x = 2\n g(x)'), 3);
        assert.equal(pathsOf(' match a:\n  case 1: x = 1\n  case _: x = 2\n g(x)'), 2);
    });

    it('takes a capture, or an or-pattern or as-pattern holding one, unguarded, as an irrefutable case', () => {
        assert.equal(pathsOf(' match a:\n  case 1: x = 1\n  case y: x = y\n g(x)'), 2);
        assert.equal(pathsOf(' match a:\n  case 1: x = 1\n  case y as z: x = z\n g(x)'), 2);
        assert.equal(pathsOf(' match a:\n  case 1: x = 1\n  case 2 | _: x = 2\n g(x)'), 2);
        assert.equal(pathsOf(' match a:\n  case 1: x = 1\n  case [_]: x = 2\n g(x)'), 3);
        assert.equal(pathsOf(' match a:\n  case 1: x = 1\n  case _ if b: x = 2\n g(x)'), 3);
    });

    it('takes a case by the paths on which its guard holds', () => {
        assert.equal(pathsOf(' match a:\n  case 1 if (b if c else not b): x = 1\n  case _: x = 2\n g(x)'), 2 + 1);
        assert.equal(pathsOf(' match a:\n  case 1 if b and c: x = 1\n  case _: x = 2\n g(x)'), 1 + 1);
    });

    it('takes a raise in a try with a handler as the way into the handler, not an exit', () => {
        assert.equal(pathsOf(' try: raise E(a)\n except E: pass\n if a: g()'), 2);
        assert.equal(pathsOf(' try:\n  if a: raise E\n  g(a)\n except E: h()'), 2);
    });

    it('adds the handlers of a try', () => {
        assert.equal(pathsOf(' try: x = g(a)\n except E: x = 1\n except F: return\n h(x)'), 3);
    });

    it('runs a finally after every path of its try, a return or raise among them', () => {
        assert.equal(pathsOf(' try: return a\n finally:\n  if b: g()'), 2);
        assert.equal(pathsOf(' try:\n  if a: raise E\n finally:\n  if b: g()\n h()'), 4);
    });

    it("counts a loop as its body's cases", () => {
        assert.equal(pathsOf(' for x in a:\n  if x: g(x)'), 2);
    });

    it('counts a search as found or not', () => {
        assert.equal(pathsOf(' for x in a:\n  if x: return x\n return None'), 2);
    });

    it('counts a conditional expression as two', () => {
        assert.equal(pathsOf(' return 1 if a else 2'), 2);
    });

    it("adds a conditional expression's arms, as an if's", () => {
        assert.equal(pathsOf(' return 1 if a else (2 if b else 3)'), 3);
        assert.equal(pathsOf(' return g(1 if a else 2) if b else 3'), 3);
    });

    it('counts and/or as the conditional expressions they abbreviate', () => {
        assert.equal(pathsOf(' return a or b'), pathsOf(' return a if a else b'));
        assert.equal(pathsOf(' return a or b or c'), 3);
        assert.equal(pathsOf(' return (a and b) or c'), 3);
    });

    it('takes a test by the paths on which it holds and those on which it fails', () => {
        assert.equal(pathsOf(' if a or b: g()'), 2 + 1);
        assert.equal(pathsOf(' if not (a and b): g()\n else: h()'), 2 + 1);
        assert.equal(pathsOf(' return 1 if a or b else 2'), 2 + 1);
        assert.equal(pathsOf(' return [x for x in a if x or b]'), 2 + 1);
    });

    it('counts an expression standing as a statement as that expression', () => {
        assert.equal(pathsOf(' g(a) if b else h(a)'), 2);
        assert.equal(pathsOf(' (g(x) for x in a if x)'), 2);
        assert.equal(pathsOf(' lambda: [x for x in a if x]'), 1);
    });

    it('counts a return once though its display is split', () => {
        assert.equal(pathsOf(' if a: raise E\n return a, a'), 2);
    });

    it('adds a continue in a loop like an exit', () => {
        assert.equal(pathsOf(' for x in a:\n  if x: continue\n  if b: g()'), 3);
    });

    it('adds a break in a loop like an exit', () => {
        assert.equal(pathsOf(' while a:\n  if b: break\n  if c: g()\n h(a)'), 3);
    });

    it("takes a break past the loop's else, and a continue through it", () => {
        assert.equal(pathsOf(' for x in a:\n  if x: break\n else:\n  if b: g()'), 1 + 2);
        assert.equal(pathsOf(' for x in a:\n  if x: continue\n else:\n  if b: g()'), 2 * 2);
    });

    it('continues after the loop a continue leaves', () => {
        assert.equal(pathsOf(' for x in a:\n  if x: continue\n if b: g(x)'), 4);
    });

    it("keeps an inner loop's continue inside it", () => {
        assert.equal(pathsOf(' for x in a:\n  for y in x:\n   if y: continue\n  if b: g()'), 2 * 2);
    });

    it('counts a filtered comprehension as the loop it abbreviates', () => {
        assert.equal(pathsOf(' for x in a:\n  if x: g(x)'), 2);
        assert.equal(pathsOf(' list(g(x) for x in a if x)'), 2);
        assert.equal(pathsOf(' return {x: g(x) for x in a if x}'), 2);
    });

    it("counts a comprehension's generators as nested loops", () => {
        assert.equal(pathsOf(' for x in a:\n  for y in x: g(y)'), 1);
        assert.equal(pathsOf(' [g(y) for x in a for y in x]'), 1);
    });

    it("counts a comprehension in another's element within it", () => {
        const loop = pathsOf(' for x in a:\n  for y in x:\n   g(y if b else c)');
        assert.equal(pathsOf(' [[g(y if b else c) for y in x] for x in a]'), loop);
    });

    it('multiplies by the comprehensions a statement holds', () => {
        assert.equal(pathsOf(' g([x for x in a if x], {y for y in b if y})'), 2 * 2);
    });

    it('counts no comprehension inside a lambda', () => {
        assert.equal(pathsOf(' g(lambda: [x for x in a if x])'), 1);
    });
});

describe('paths, where the checker finds a statement never completing', () => {
    /** The paths of each function of a one-module package whose module is `source`, by name. */
    async function checkedPaths(source: string): Promise<Record<string, number>> {
        const rows = await score({ package: 'example', modules: { 'example.py': source } });
        return Object.fromEntries(
            rows.map((r) => [r.qualname.slice(r.qualname.lastIndexOf('.') + 1), r.columns['paths']!.constant]),
        );
    }

    it('takes a call that never returns as an exit, and what it governs', async () => {
        const source = [
            'import sys',
            'from typing import NoReturn',
            'def fail() -> NoReturn:',
            '    raise ValueError',
            'def by_exit(a: int) -> None:',
            '    if a > 1: print(a)',
            '    if not a: sys.exit(1)',
            '    if a > 2: print(a)',
            'def in_a_loop(xs: list[int], b: bool) -> None:',
            '    for x in xs:',
            '        if x: fail()',
            '    if b: print(b)',
        ].join('\n');
        assert.deepEqual(await checkedPaths(source), { fail: 1, by_exit: 2 * 1 * 2 + 2, in_a_loop: 1 * 2 + 1 });
    });

    it('takes a raise a manager swallows as an empty handler', async () => {
        const source = [
            'from contextlib import suppress',
            'def f(a: bool) -> None:',
            '    with suppress(KeyError):',
            '        raise KeyError(a)',
            '    if a: print(a)',
            'def g(a: bool) -> None:',
            '    with open("x"):',
            '        raise KeyError(a)',
            '    if a: print(a)',
        ].join('\n');
        assert.deepEqual(await checkedPaths(source), { f: 2, g: 1 });
    });

    it('counts no path past a loop the checker finds never left', async () => {
        const source = [
            'def ready() -> bool:',
            '    return True',
            'def poll(b: bool) -> int:',
            '    while True:',
            '        if ready(): return 1',
            '    if b: print(b)',
            '    return 0',
        ].join('\n');
        assert.equal((await checkedPaths(source))['poll'], 2);
    });
});

describe('the calibration columns', () => {
    it('count branch points', () => {
        const source = [
            'def f(a):',
            '    if isinstance(a, int):',
            '        return [x for x in a if x]',
            '    return 1 if a else 2',
        ].join('\n');
        assert.equal(one(branches, source), 4);
    });

    it('count mentions of object', () => {
        assert.equal(one(objects, 'def f(a: object, b: object):\n return g(a, b)'), 0);
        assert.equal(one(objects, 'def f(a):\n return cast(object, a)'), 1);
    });

    it('count no object in a string annotation or a type comment', () => {
        assert.equal(one(objects, 'def f(a):\n x: "object" = a\n y = a  # type: object\n return x, y'), 0);
    });

    it('count attributes of self read', () => {
        assert.equal(one(selfReads, 'def f(self):\n return self.a + self.a + self.b'), 2);
    });

    it('count no attribute of self read where it is assigned', () => {
        assert.equal(one(selfReads, 'def f(self):\n self.a += 1\n self.a, self.c = self.d\n del self.a'), 1);
    });
});

describe('selfWrites', () => {
    it('counts attributes of self assigned', () => {
        const source = 'def f(self):\n self.a = 1\n self.a += self.b\n self.c: int = 0';
        assert.equal(components(part(source).node).length, 2);
        assert.equal(one(selfWrites, 'def f(self, x):\n self.a = self.c = x'), 2);
    });

    it('counts a write once per path through it', () => {
        assert.equal(one(selfWrites, 'def f(self, a):\n if a: g()\n self.x = a'), 2);
    });

    it('weighs only the paths a write is on', () => {
        assert.equal(one(selfWrites, 'def f(self, a, b):\n if a: g()\n if b: return\n self.x = a'), 2);
    });

    it('counts a write on an exiting path', () => {
        assert.equal(one(selfWrites, 'def f(self, a):\n if a:\n  self.x = a\n  return\n g()'), 1);
    });

    it('counts each write in a statement on its paths', () => {
        assert.equal(one(selfWrites, 'def f(self, a):\n self.x = 1 if a else 2'), 2);
    });

    it('counts an attribute once on a path that assigns it twice', () => {
        assert.equal(one(selfWrites, 'def f(self, a):\n self.x = a\n self.x += 1'), 1);
        assert.equal(one(selfWrites, 'def f(self, a):\n if a: self.x = 1\n self.x = 2'), 2);
        assert.equal(one(selfWrites, 'def f(self, a):\n self.x = 1\n if a:\n  self.x = 2\n  return\n g()'), 2);
    });
});

describe('names', () => {
    it('counts what the part names', () => {
        assert.equal(names(part('def f():\n    return g(h())', ['m.g', 'm.h'])), 2);
    });

    it('counts a name once per component that names it', () => {
        assert.equal(names(part('def f(a, b):\n    g(a)\n    g(b)', ['m.g'])), 2);
        assert.equal(names(part('def f(a):\n    g(a)\n    g(a)', ['m.g'])), 1);
    });

    it("counts a parameter's annotation and default in each component that mentions the parameter", () => {
        assert.equal(names(part('def f(a: G, b: G = g) -> H:\n    G(a)\n    return H(b)', ['m.G', 'm.H', 'm.g'])), 4);
        assert.equal(names(part('def f(a: G):\n    g(a)', ['m.G', 'm.g'])), 2);
    });

    it("counts an unread parameter's annotation and default on their own, as a component's", () => {
        assert.equal(names(part('def f(a: G, b: G = g):\n    pass', ['m.G', 'm.g'])), 3);
    });

    it("charges each element of a returned tuple its own element's annotation", () => {
        assert.equal(names(part('def f(a, b) -> tuple[G, H]:\n    return g(a), h(b)', ['m.G', 'm.H'])), 2);
        assert.equal(names(part('def f(a, b) -> tuple[G, ...]:\n    return g(a), h(b)', ['m.G'])), 2);
        assert.equal(names(part('def f(a, b) -> Sequence[G]:\n    return g(a), h(b)', ['m.G'])), 2);
        assert.equal(names(part('def f(a, b) -> Iterator[tuple[G, H]]:\n    yield g(a), h(b)', ['m.G', 'm.H'])), 2);
    });

    it('charges the whole return annotation to a component returning other than a split element', () => {
        assert.equal(names(part('def f(a: H) -> tuple[G, H]:\n    return a', ['m.G', 'm.H'])), 2);
    });

    it('counts a return annotation no component returns on its own', () => {
        assert.equal(names(part('def f(a) -> H:\n    H(a)', ['m.H'])), 2);
    });

    it('counts decorators and type parameters in each component', () => {
        assert.equal(names(part('@d\ndef f(a, b):\n    g(a)\n    h(b)', ['m.d'])), 2);
        assert.equal(names(part('def f[T: G](a, b):\n    g(a)\n    h(b)', ['m.G'])), 2);
        assert.equal(names(part('@G\ndef f(a: G):\n    g(a)', ['m.G', 'm.g'])), 2);
    });

    it('counts decorators once where the body has no component', () => {
        assert.equal(names(part('@d\ndef f(a) -> G:\n    pass', ['m.d', 'm.G'])), 2);
    });
});

describe('lookups', () => {
    it('counts as names do, the signature by use', () => {
        const source = 'def f(a: str, b: str, c=json.loads) -> None:\n    print(a.strip())\n    print(len(b))';
        const looked = ['builtins.str', 'builtins.print', 'builtins.str.strip', 'builtins.len', 'json.loads'];
        assert.equal(lookups(part(source, [], looked)), 3 + 3 + 1);
    });
});

describe('row', () => {
    it('sums paths and their writes, plus names and lookups', () => {
        const source = [
            'def f(self, a, b):',
            '    if a:',
            '        self.x = 1',
            '    self.y = b',
            '    g(len(b))',
        ].join('\n');
        const result = row(part(source, ['m.g'], ['builtins.len']));
        assert.equal(result.qualname, 'm.f');
        assert.deepEqual(result.columns['paths'], Poly.of(2 + 1));
        assert.deepEqual(result.columns['self_writes'], Poly.of(2));
        assert.deepEqual(result.columns['names'], Poly.of(1));
        assert.deepEqual(result.columns['lookups'], Poly.of(1));
        assert.deepEqual(result.score, Poly.of(2 + 1 + (1 + 1) + 1 + 1));
    });

    it('names every column', () => {
        assert.deepEqual(Object.keys(row(part('def f(): pass')).columns).sort(), [
            'branches',
            'contract',
            'lookups',
            'names',
            'objects',
            'paths',
            'self_reads',
            'self_writes',
            'untold',
        ]);
    });

    it('prices each untold fact at UNTOLD_PRICE', () => {
        const plain = part('def f(a: int) -> int:\n    return a');
        const untold = { ...plain, untold: [{ node: plain.node, what: 'return' }] };
        assert.deepEqual(row(untold).columns['untold'], Poly.of(1));
        assert.deepEqual(row(untold).score, row(plain).score.plus(Poly.of(UNTOLD_PRICE)));
    });
});
