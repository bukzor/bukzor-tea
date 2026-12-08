import assert from 'node:assert/strict';
import { describe, it } from 'node:test';

import { ParseNodeType } from '#pyright/parser/parseNodes';

import { parseModule } from './testing';

describe('parseModule', () => {
    it('gives the module node of one source', () => {
        const module = parseModule('def f(x):\n    return x\n\nclass C:\n    pass\n');
        assert.deepEqual(
            module.d.statements.map((s) => s.nodeType),
            [ParseNodeType.Function, ParseNodeType.Class],
        );
    });

    it('parses the syntax of Python 3.14', () => {
        const module = parseModule('type Pair[T] = tuple[T, T]\n');
        assert.equal(module.d.statements[0]?.nodeType, ParseNodeType.StatementList);
    });

    it('refuses a source with a syntax error', () => {
        assert.throws(() => parseModule('def f(:\n'), /syntax error/);
    });
});
