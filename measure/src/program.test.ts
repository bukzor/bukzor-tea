import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
import { describe, it } from 'node:test';

import { ParseNodeType } from '#pyright/parser/parseNodes';

import { checkPackage, type Diagnostic, type Sources } from './program';

const PYTHON = path.resolve(__dirname, '../../python');
const EXAMPLES = path.resolve(__dirname, '../test/examples');

/** Each diagnostic as `path:line rule`, line 1-based, sorted. */
function brief(diagnostics: readonly Diagnostic[]): string[] {
    return diagnostics.map((d) => `${d.path}:${d.line + 1} ${d.rule}`).sort();
}

describe('checkPackage, under the default configuration', () => {
    const sources: Sources = {
        package: 'pkg',
        modules: {
            '__init__.py': '',
            'a.py': 'def f() -> int:\n    return 1\n',
            'sub/b.py': [
                'from pkg.a import f',
                'from ..a import f as g',
                '',
                '',
                'def h() -> str:',
                '    return f() + g()',
                '',
            ].join('\n'),
            'sub/c.py': 'import pytest\nfrom pkg import missing\n\nmissing(pytest)\n',
        },
    };

    it('gives each module, in order of path, with its dotted name and parse tree', async () => {
        const checked = await checkPackage(sources);
        try {
            assert.deepEqual(
                checked.modules.map((m) => [m.path, m.name, m.tree.nodeType]),
                [
                    ['__init__.py', '__init__', ParseNodeType.Module],
                    ['a.py', 'a', ParseNodeType.Module],
                    ['sub/b.py', 'sub.b', ParseNodeType.Module],
                    ['sub/c.py', 'sub.c', ParseNodeType.Module],
                ],
            );
        } finally {
            checked.dispose();
        }
    });

    it('resolves imports among the sources, and only among them, with no Python environment', async () => {
        const checked = await checkPackage(sources);
        try {
            assert.deepEqual(brief(checked.diagnostics()), [
                'sub/b.py:6 reportReturnType',
                'sub/c.py:1 reportMissingImports',
                'sub/c.py:2 reportAttributeAccessIssue',
                'sub/c.py:2 reportUnknownVariableType',
            ]);
        } finally {
            checked.dispose();
        }
    });

    it('gives the type evaluator', async () => {
        const checked = await checkPackage(sources);
        try {
            const [a] = checked.modules.filter((m) => m.path === 'a.py');
            const f = a?.tree.d.statements[0];
            assert.equal(f?.nodeType, ParseNodeType.Function);
            const type = checked.evaluator.getTypeOfFunction(f)?.decoratedType;
            assert.equal(type && checked.evaluator.printType(type), '() -> int');
        } finally {
            checked.dispose();
        }
    });
});

describe('checkPackage, under the configuration of a directory', () => {
    it('sees the sources in place of the package directory there, in its Python environment', async () => {
        const only = 'import pytest\nfrom tea import pump\n\nprint(pytest, pump)\n';
        const checked = await checkPackage({ package: 'tea', modules: { 'only.py': only } }, PYTHON);
        try {
            assert.deepEqual(brief(checked.diagnostics()), [
                'only.py:2 reportAttributeAccessIssue',
                'only.py:2 reportUnknownVariableType',
                'only.py:4 reportUnknownArgumentType',
            ]);
        } finally {
            checked.dispose();
        }
    });
});

/**
 * Each case of `test/examples/` that refutes "`checkPackage` reports what the CLI reports", by why: its comparison
 * runs, but as a todo, and stays as the regression test that shows it (`test/examples/README.md`).
 */
const REFUTED: Readonly<Record<string, string>> = {
    'checker/excluded-file': 'checkPackage checks a file its configuration excludes',
};

describe('checkPackage, on each case of test/examples/, under its configuration', () => {
    for (const dir of cases(EXAMPLES)) {
        const name = path.relative(EXAMPLES, dir);
        it(`${name}: reports what the CLI reported there`, { todo: REFUTED[name] }, async () => {
            const checked = await checkPackage(readPackage(packageOf(dir)), dir);
            let ours;
            try {
                ours = checked.diagnostics();
            } finally {
                checked.dispose();
            }
            const recorded = JSON.parse(fs.readFileSync(path.join(dir, 'diagnostics.json'), 'utf8')) as {
                path: string;
                range: { start: { line: number; character: number } };
                rule: string | null;
                severity: Diagnostic['severity'];
            }[];
            // The range's end is not compared: `Diagnostic` does not carry it.
            const key = (d: Pick<Diagnostic, 'path' | 'line' | 'character' | 'severity'> & { rule?: string | null }) =>
                `${d.path}:${d.line + 1}:${d.character} ${d.severity} ${d.rule ?? '-'}`;
            assert.deepEqual(ours.map(key).sort(), recorded.map((d) => key({ ...d, ...d.range.start })).sort());
        });
    }
});

/** Every case of `test/examples/`, in order of path: a directory holding a `pyproject.toml` (as its `record.py`). */
function cases(root: string): string[] {
    return (fs.readdirSync(root, { recursive: true }) as string[])
        .filter((rel) => path.basename(rel) === 'pyproject.toml')
        .map((rel) => path.join(root, path.dirname(rel)))
        .sort();
}

/** A case's package: its only subdirectory. */
function packageOf(dir: string): string {
    const [only, ...more] = fs.readdirSync(dir, { withFileTypes: true }).filter((e) => e.isDirectory());
    if (!only || more.length) throw new Error(`${dir}: not one package`);
    return path.join(dir, only.name);
}

/** Every `.py` file under `root`, test code included, as the CLI checks it. */
function readPackage(root: string): Sources {
    const modules: Record<string, string> = {};
    for (const rel of (fs.readdirSync(root, { recursive: true }) as string[]).sort()) {
        if (rel.endsWith('.py')) modules[rel] = fs.readFileSync(path.join(root, rel), 'utf8');
    }
    return { package: path.basename(root), modules };
}
