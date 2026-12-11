import assert from 'node:assert/strict';
import { describe, it } from 'node:test';

import { row } from './columns';
import { parts } from './parts';
import { checkPackage } from './program';

/** The parts of the package `pkg`, under the default configuration, from sources dedented. */
async function partsOf(modules: Record<string, string>) {
    const dedented = Object.fromEntries(Object.entries(modules).map(([p, source]) => [p, dedent(source)]));
    const checked = await checkPackage({ package: 'pkg', modules: dedented });
    try {
        return parts(checked);
    } finally {
        checked.dispose();
    }
}

/** Each part's names, sorted, by qualname. */
async function names(modules: Record<string, string>): Promise<Record<string, string[]>> {
    return Object.fromEntries((await partsOf(modules)).map((p) => [p.qualname, [...p.names].sort()]));
}

/** Drops a leading newline, and the indentation of the source's first line from each line. */
function dedent(source: string): string {
    const text = source.replace(/^\n/, '');
    const indent = /^ */.exec(text)![0].length;
    return text
        .split('\n')
        .map((line) => line.slice(Math.min(indent, /^ */.exec(line)![0].length)))
        .join('\n');
}

describe('parts', () => {
    it('lists functions and methods, in order of modules by path', async () => {
        const found = await partsOf({
            'b.py': 'def g(): pass\n',
            'a.py': 'class C:\n    def m(self): pass\n    def n(self): pass\n',
            'sub/c.py': 'def f():\n    def inner(): pass\n',
        });
        assert.deepEqual(
            found.map((p) => p.qualname),
            ['a.C.m', 'a.C.n', 'b.g', 'sub.c.f', 'sub.c.f.<locals>.inner'],
        );
    });

    it('finds every function, method and lambda, wherever it stands', async () => {
        const found = await partsOf({
            'm.py': `
                if True:
                    def f():
                        class Local:
                            def method(self): pass
                class Outer:
                    class Inner:
                        def m(self): pass
                    def n(self): return lambda: 1
                key = lambda x: x
                `,
        });
        assert.deepEqual(
            found.map((p) => p.qualname),
            [
                'm.f',
                'm.f.<locals>.Local.method',
                'm.Outer.Inner.m',
                'm.Outer.n',
                'm.Outer.n.<locals>.<lambda>',
                'm.<lambda>',
            ],
        );
    });

    it('names a module-level definition', async () => {
        const got = await names({
            'm.py': `
                type Alias = int
                LIMIT = 3
                class C: pass
                def g(): pass
                def f():
                    return g, C, LIMIT, Alias
                `,
        });
        assert.deepEqual(got['m.f'], ['m.Alias', 'm.C', 'm.LIMIT', 'm.g']);
    });

    it('leaves out its own name', async () => {
        assert.deepEqual((await names({ 'm.py': 'def f():\n    return f()\n' }))['m.f'], []);
    });

    it('leaves out builtins and outside imports', async () => {
        const got = await names({
            'm.py': `
                import json
                from dataclasses import dataclass
                @dataclass
                class C:
                    def f(self) -> object:
                        return json.dumps(len(()))
                `,
        });
        assert.deepEqual(got['m.C.f'], ['m.C']);
    });

    it('names nothing by an import, a `global` or a keyword argument alone', async () => {
        const got = await names({
            'm.py': `
                from dataclasses import dataclass
                COUNT = 0
                def f(): pass
                @dataclass
                class C:
                    field: int
                `,
            'use.py': `
                from .m import C
                def part():
                    from .m import f
                    import pkg.m
                    global COUNT
                    return C(field=1)
                `,
        });
        assert.deepEqual(got['use.part'], ['m.C']);
    });
});

describe('parts, shadowing', () => {
    it('shadows a definition by a parameter', async () => {
        const got = await names({
            'm.py': `
                def gives(): pass
                class SyncPerformer:
                    def __init__(self, gives):
                        def asking(caused):
                            return gives(caused)
                `,
        });
        assert.deepEqual(got['m.SyncPerformer.__init__'], ['m.SyncPerformer']);
    });

    it('shadows by locals of every kind', async () => {
        const got = await names({
            'm.py': `
                def a(): pass
                def b(): pass
                def c(): pass
                def d(): pass
                def e(): pass
                def f(): pass
                def h(): pass
                def part(x):
                    a = 1
                    for b in x: pass
                    with x as c: pass
                    try: pass
                    except Exception as d: pass
                    match x:
                        case [e, *f]: pass
                        case {**h}: pass
                    return a, b, c, d, e, f, h
                `,
        });
        assert.deepEqual(got['m.part'], []);
    });

    it('shadows by comprehension targets in the comprehension only', async () => {
        const got = await names({
            'm.py': `
                def x(): pass
                def inside(xs):
                    return [x for x in xs]
                def outside(xs):
                    return [0 for x in xs], x
                `,
        });
        assert.deepEqual(got['m.inside'], []);
        assert.deepEqual(got['m.outside'], ['m.x']);
    });

    it('does not shadow by a class body in its methods', async () => {
        const got = await names({
            'm.py': `
                def y(): pass
                def part():
                    class Local:
                        y = 1
                        def method(self):
                            return y
                `,
        });
        assert.deepEqual(got['m.part.<locals>.Local.method'], ['m.part.<locals>.Local', 'm.y']);
    });

    it('shadows by a nested scope inside it only', async () => {
        const got = await names({
            'm.py': `
                def x(): pass
                def y(): pass
                def part():
                    def inner(x):
                        return x, y
                    lam = lambda y: y
                    return x, inner, lam
                `,
        });
        assert.deepEqual(got['m.part'], ['m.part.<locals>.inner', 'm.x']);
        assert.deepEqual(got['m.part.<locals>.inner'], ['m.y']);
    });

    it('follows global to the module', async () => {
        const got = await names({
            'm.py': `
                COUNT = 0
                def part():
                    global COUNT
                    COUNT = 1
                `,
        });
        assert.deepEqual(got['m.part'], ['m.COUNT']);
    });

    it('counts no type parameter', async () => {
        const got = await names({
            'm.py': `
                class T: pass
                class Box[T]:
                    def get[U](self, u: U) -> T: ...
                def first[T](xs: list[T]) -> T: ...
                `,
        });
        assert.deepEqual(got['m.Box.get'], ['m.Box']);
        assert.deepEqual(got['m.first'], []);
    });
});

describe('parts, annotations and decorators', () => {
    it('names what they name', async () => {
        const got = await names({
            'm.py': `
                class In: pass
                class Out: pass
                def deco(f): return f
                DEFAULT = In()
                @deco
                def part(x: In = DEFAULT) -> Out: ...
                `,
        });
        assert.deepEqual(got['m.part'], ['m.DEFAULT', 'm.In', 'm.Out', 'm.deco']);
    });
});

describe('parts, self', () => {
    it("names the class's own method and attributes", async () => {
        const got = await names({
            'm.py': `
                class C:
                    field: int
                    LIMIT = 3
                    def __init__(self):
                        self.state = 0
                    def other(self): pass
                    def part(self):
                        return self.field, self.LIMIT, self.state, self.other()
                `,
        });
        assert.deepEqual(got['m.C.part'], ['m.C', 'm.C.LIMIT', 'm.C.field', 'm.C.other', 'm.C.state']);
        assert.deepEqual(got['m.C.__init__'], ['m.C', 'm.C.state']);
    });

    it('names through a base class of the package', async () => {
        const got = await names({
            'base.py': `
                class Base[T]:
                    def __init__(self): self.modules = ()
                    def perform(self): pass
                `,
            'm.py': `
                from .base import Base
                class C[T](Base[T]):
                    def __init__(self):
                        super().__init__()
                    def part(self):
                        return self.perform(), self.modules
                `,
        });
        assert.deepEqual(got['m.C.part'], ['base.Base.modules', 'base.Base.perform', 'm.C']);
        assert.deepEqual(got['m.C.__init__'], ['base.Base.__init__', 'm.C']);
    });

    it('finds self inside a nested function', async () => {
        const got = await names({
            'm.py': `
                class C:
                    def other(self): pass
                    def part(self):
                        def inner(): return self.other()
                `,
        });
        assert.deepEqual(got['m.C.part'], ['m.C']);
        assert.deepEqual(got['m.C.part.<locals>.inner'], ['m.C.other']);
    });

    it('leaves out what the class does not define', async () => {
        const got = await names({
            'm.py': `
                def append(): pass
                class C:
                    def part(self):
                        self.queue.append(1)
                `,
        });
        assert.deepEqual(got['m.C.part'], ['m.C']);
    });

    it("names its class by self or cls, as a function's annotation names its parameter's class", async () => {
        const got = await names({
            'm.py': `
                class C:
                    def by_self(self): pass
                    @classmethod
                    def by_cls(cls): pass
                    @staticmethod
                    def by_none(x): pass
                    def annotated(self: "C"): pass
                `,
        });
        assert.deepEqual(got, {
            'm.C.by_self': ['m.C'],
            'm.C.by_cls': ['m.C'],
            'm.C.by_none': [],
            'm.C.annotated': ['m.C'],
        });
    });

    it('scores a method as the function taking its object, self read or not', async () => {
        const totals = async (source: string) =>
            Object.fromEntries((await partsOf({ 'm.py': source })).map((p) => [p.qualname, `${row(p).score}`]));
        const got = await totals(`
            class C:
                x: int
                def read(self) -> int:
                    return self.x
                def unread(self, a: int) -> int:
                    return a
            def read(c: C) -> int:
                return c.x
            def unread(c: C, a: int) -> int:
                return a
            `);
        assert.equal(got['m.C.read'], got['m.read']);
        assert.equal(got['m.C.unread'], got['m.unread']);
    });

    it("takes a static method's first parameter as a plain one", async () => {
        const got = await names({
            'm.py': `
                class C:
                    def other(self): pass
                    @staticmethod
                    def part(x):
                        return x.other
                `,
        });
        assert.deepEqual(got['m.C.part'], []);
    });

    it("takes a class method's first parameter as the class", async () => {
        const got = await names({
            'm.py': `
                class C:
                    def other(self): pass
                    @classmethod
                    def part(cls):
                        return cls.other
                `,
        });
        assert.deepEqual(got['m.C.part'], ['m.C', 'm.C.other']);
    });

    it("names the base class's declaration of an attribute a subclass assigns", async () => {
        const got = await names({
            'm.py': `
                class Base:
                    def __init__(self):
                        self.modules: tuple[int, ...] = ()
                class Sub(Base):
                    def __init__(self):
                        super().__init__()
                        self.modules = (1,)
                `,
        });
        assert.deepEqual(got['m.Sub.__init__'], ['m.Base.__init__', 'm.Base.modules', 'm.Sub']);
    });
});

describe('parts, through types', () => {
    it('names an attribute of a value of a type of the package', async () => {
        const got = await names({
            'm.py': `
                class C:
                    def method(self): pass
                def make() -> C: return C()
                def part(c: C):
                    made = make()
                    return c.method, made.method
                `,
        });
        assert.deepEqual(got['m.part'], ['m.C', 'm.C.method', 'm.make']);
    });

    it('names each definition a reference with several declarations lands in', async () => {
        const got = await names({
            'm.py': `
                class A:
                    def f(self): pass
                class B:
                    def f(self): pass
                def part(x: A | B):
                    return x.f()
                `,
        });
        assert.deepEqual(got['m.part'], ['m.A', 'm.A.f', 'm.B', 'm.B.f']);
    });
});

describe('parts, imports', () => {
    it('resolves relative and absolute from-imports', async () => {
        const got = await names({
            'a.py': 'class X: pass\nclass Y: pass\n',
            'sub/b.py': 'class Z: pass\n',
            'sub/c.py': `
                from .b import Z
                from ..a import X
                from pkg.a import Y
                def part(): return X, Y, Z
                `,
        });
        assert.deepEqual(got['sub.c.part'], ['a.X', 'a.Y', 'sub.b.Z']);
    });

    it('resolves a re-export to the definition', async () => {
        const got = await names({
            '__init__.py': '',
            'machine.py': 'class Machine: pass\n',
            'tea.py': 'from .machine import Machine as Machine\n',
            'use.py': `
                from pkg import tea
                from pkg.tea import Machine
                def part(): return tea.Machine, Machine
                `,
        });
        assert.deepEqual(got['use.part'], ['machine.Machine']);
    });

    it('resolves imported modules', async () => {
        const got = await names({
            'm.py': 'def f(): pass\n',
            'sub/n.py': 'def g(): pass\n',
            'use.py': `
                import pkg.m as m
                import pkg.sub.n
                from . import m as m2
                def part(): return m.f, pkg.sub.n.g, m2.f
                `,
        });
        assert.deepEqual(got['use.part'], ['m.f', 'sub.n.g']);
    });

    it('resolves an import inside the part', async () => {
        const got = await names({
            'm.py': 'def f(): pass\n',
            'use.py': `
                def f(): pass
                def part():
                    from .m import f
                    return f
                `,
        });
        assert.deepEqual(got['use.part'], ['m.f']);
    });

    it('names a class member through its class', async () => {
        const got = await names({
            'm.py': 'class C:\n    def method(self): pass\n',
            'use.py': 'from .m import C\ndef part(): return C.method\n',
        });
        assert.deepEqual(got['use.part'], ['m.C', 'm.C.method']);
    });

    it('survives a cycle of re-exports', async () => {
        const got = await names({
            'a.py': 'from .b import X as X\n',
            'b.py': 'from .a import X as X\n',
            'use.py': 'from .a import X\ndef part(): return X\n',
        });
        assert.deepEqual(got['use.part'], []);
    });
});

describe('parts, unreachable code', () => {
    it('names by scope what code the checker judges unreachable mentions', async () => {
        const got = await names({
            'm.py': `
                import sys
                from typing import TYPE_CHECKING
                LIMIT = 1
                def after_return():
                    return 0
                    return LIMIT
                def under_not_type_checking():
                    if not TYPE_CHECKING:
                        return LIMIT
                if sys.version_info < (3, 0):
                    def for_python2():
                        return LIMIT
                `,
        });
        assert.deepEqual(got, {
            'm.after_return': ['m.LIMIT'],
            'm.under_not_type_checking': ['m.LIMIT'],
            'm.for_python2': ['m.LIMIT'],
        });
    });

    it('names an attribute of a module, a class or an alias of one there', async () => {
        const got = await names({
            'lib.py':
                'LIMIT = 1\nclass Base:\n    def inherited(self): pass\nclass C(Base):\n    def method(self): pass\n',
            'sub/n.py': 'def g(): pass\n',
            'use.py': `
                import pkg.sub.n
                from . import lib
                from .lib import C as D
                def part():
                    return 0
                    return lib.LIMIT, lib.C.method, D.method, D.inherited, pkg.sub.n.g
                `,
        });
        assert.deepEqual(got['use.part'], ['lib.Base.inherited', 'lib.C', 'lib.C.method', 'lib.LIMIT', 'sub.n.g']);
    });

    it('names no attribute whose base resolves only through types', async () => {
        const got = await names({
            'm.py': `
                class C:
                    def method(self) -> int:
                        return 0
                        return self.other()
                    def other(self) -> int: return 1
                def part(c: C) -> int:
                    return 0
                    return c.method()
                `,
        });
        assert.deepEqual(got, { 'm.C.method': ['m.C'], 'm.C.other': ['m.C'], 'm.part': ['m.C'] });
    });
});

/** Each part's lookups, sorted, by qualname. */
async function lookups(modules: Record<string, string>): Promise<Record<string, string[]>> {
    return Object.fromEntries(
        (await partsOf(modules)).map((p) => [
            p.qualname,
            [...new Set([...p.lookups.values()].flatMap((s) => [...s]))].sort(),
        ]),
    );
}

describe('lookups', () => {
    it('are the members outside the package a part names, a module none', async () => {
        const got = await lookups({
            'm.py': `
                import json
                def g(): pass
                def f(line: str) -> int:
                    g()
                    return len(json.loads(line.strip()))
                `,
        });
        assert.deepEqual(got['m.f'], ['builtins.len', 'builtins.str.strip', 'json.loads']);
    });

    it('are no type an annotation names, which widths price', async () => {
        const got = await lookups({
            'm.py': `
                from typing import Literal
                def f(line: str, mode: Literal["a", "b"]) -> int:
                    width: int = len(line)
                    return width if mode == "a" else int(line)
                `,
        });
        assert.deepEqual(got['m.f'], ['builtins.int', 'builtins.len']);
    });

    it('are the positions read in a value of a fixed-length tuple type, and no other subscript', async () => {
        const got = await lookups({
            'm.py': `
                type Page = tuple[int, int, int]
                def f(page: Page, rows: tuple[int, ...], k: int) -> int:
                    return page[0] * page[2] + rows[0] + page[k]
                `,
        });
        assert.deepEqual(got['m.f'], ['Page[0]', 'Page[2]']);
    });
});
