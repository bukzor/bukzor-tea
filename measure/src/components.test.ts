import assert from 'node:assert/strict';
import { describe, it } from 'node:test';

import { type FunctionNode, type ParseNode, ParseNodeType } from '#pyright/parser/parseNodes';

import { type Unit, components } from './components';
import { parseModule } from './testing';

/** The first statement of `source`, which must be a function. */
function functionOf(source: string): FunctionNode {
    const node = parseModule(source).d.statements[0];
    assert.equal(node?.nodeType, ParseNodeType.Function, source);
    return node as FunctionNode;
}

/** Each component of the first function in `source`, each unit as its source text. */
function componentsOf(source: string): string[][] {
    const text = (node: ParseNode) => source.slice(node.start, node.start + node.length);
    const unit = ({ node, element }: Unit) =>
        element ? `${node.nodeType === ParseNodeType.Return ? 'return' : 'yield'} ${text(element.expr)}` : text(node);
    return components(functionOf(source)).map((component) => component.map(unit));
}

describe('components', () => {
    it('separates statements that share nothing', () => {
        assert.deepEqual(componentsOf('def f(a, b):\n g(a)\n h(b)'), [['g(a)'], ['h(b)']]);
    });

    it('has none for a docstring or pass', () => {
        assert.deepEqual(componentsOf("def f():\n 'doc'\n pass\n ..."), []);
    });

    it('has none for a constant alone, though __debug__ is a name', () => {
        assert.deepEqual(componentsOf('def f():\n None\n 0\n __debug__'), [['__debug__']]);
    });

    it('splits the statements of one line', () => {
        assert.deepEqual(componentsOf('def f(a, b):\n g(a); h(b)'), [['g(a)'], ['h(b)']]);
    });

    describe('when sharing data', () => {
        it('joins a reader to the writer of a local', () => {
            assert.deepEqual(componentsOf('def f():\n y = g()\n h(y)'), [['y = g()', 'h(y)']]);
        });

        it('joins two readers of a parameter', () => {
            assert.deepEqual(componentsOf('def f(a):\n g(a)\n h(a)'), [['g(a)', 'h(a)']]);
        });

        it('joins through an attribute of self', () => {
            assert.deepEqual(componentsOf('def f(self):\n self.n = 1\n g(self.n)'), [['self.n = 1', 'g(self.n)']]);
        });

        it('separates two attributes of self', () => {
            assert.deepEqual(componentsOf('def f(self):\n self.a = 1\n self.b = 2'), [['self.a = 1'], ['self.b = 2']]);
        });

        it('does not join through a global', () => {
            assert.deepEqual(componentsOf('def f():\n g(K)\n h(K)'), [['g(K)'], ['h(K)']]);
        });

        it('does not join through a comprehension variable', () => {
            assert.equal(componentsOf('def f():\n g([x for x in X])\n h([x for x in Y])').length, 2);
        });

        it('joins through a closure', () => {
            assert.equal(componentsOf('def f(a):\n def k():\n  return a\n g(a)').length, 1);
        });

        it('joins a nested function that captures to a later use of its name', () => {
            assert.deepEqual(componentsOf('def f(a):\n def k():\n  return a\n return k'), [
                ['def k():\n  return a', 'return k'],
            ]);
        });

        it('has none for a nested function that captures nothing, and joins nothing through its name', () => {
            assert.deepEqual(componentsOf('def f(a, b):\n def k():\n  return 1\n g(a, k)\n h(b, k)'), [
                ['g(a, k)'],
                ['h(b, k)'],
            ]);
        });

        it("does not join through a nested function's own parameter named like a local", () => {
            assert.deepEqual(componentsOf('def f(a):\n def k(a):\n  return a\n g(a)'), [['g(a)']]);
        });

        it('does not join through an attribute named like a local', () => {
            assert.equal(componentsOf('def f(a):\n g(a)\n h(o.a)').length, 2);
        });

        it('does not join through a keyword named like a local', () => {
            assert.equal(componentsOf('def f(a):\n g(a)\n h(a=1)').length, 2);
        });

        it('does not join through a name declared global', () => {
            assert.equal(componentsOf('def f():\n global y\n y = 1\n g(y)').length, 3);
        });
    });

    describe('when a branch governs', () => {
        it('joins what one branch governs', () => {
            assert.equal(componentsOf("def f(a):\n if a:\n  print('x')\n  print('y')").length, 1);
        });

        it('joins what follows an early exit', () => {
            assert.equal(componentsOf("def f(a):\n if a:\n  return\n print('x')").length, 1);
        });

        it('joins what follows a raise', () => {
            assert.equal(componentsOf("def f(a):\n if a:\n  raise E\n print('x')").length, 1);
        });

        it('does not join what follows a raise a handler catches', () => {
            assert.equal(componentsOf("def f():\n try:\n  raise E\n except E:\n  pass\n print('x')").length, 2);
        });

        it('joins what follows an assert', () => {
            assert.equal(componentsOf("def f(a):\n assert a\n print('x')").length, 1);
        });

        it('does not count a return in a nested function as an exit', () => {
            assert.equal(componentsOf("def f(a):\n def k():\n  return a\n print('x')").length, 2);
        });

        it('does not join what follows a branch without exit', () => {
            assert.equal(componentsOf("def f(a):\n if a:\n  g()\n print('x')").length, 2);
        });
    });

    describe('when giving to an output', () => {
        it('joins two yields', () => {
            assert.deepEqual(componentsOf('def f(a, b):\n yield a\n yield b'), [['yield a', 'yield b']]);
        });

        it('splits a returned tuple display', () => {
            assert.deepEqual(componentsOf('def f(a, b):\n return g(a), h(b)'), [['return g(a)'], ['return h(b)']]);
        });

        it('splits a yielded tuple display', () => {
            assert.deepEqual(componentsOf('def f(a, b):\n yield (g(a), h(b))'), [['yield g(a)'], ['yield h(b)']]);
        });

        it('joins elements that share data', () => {
            assert.equal(componentsOf('def f(a):\n return g(a), h(a)').length, 1);
        });

        it('joins an element to the same element elsewhere', () => {
            assert.deepEqual(componentsOf('def f(a, b, c, d):\n yield a, b\n yield c, d'), [
                ['yield a', 'yield c'],
                ['yield b', 'yield d'],
            ]);
        });

        it('does not split when another yield is whole', () => {
            assert.equal(componentsOf('def f(a, b, t):\n yield t\n yield a, b').length, 1);
        });

        it('keeps each dropped call apart', () => {
            assert.deepEqual(componentsOf("def f():\n print('x')\n print('y')"), [["print('x')"], ["print('y')"]]);
        });
    });
});
