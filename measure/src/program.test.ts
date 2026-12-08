import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import * as fs from 'node:fs';
import * as path from 'node:path';
import { describe, it } from 'node:test';

import { ParseNodeType } from '#pyright/parser/parseNodes';

import { checkPackage, type Diagnostic, type Sources } from './program';

const PYTHON = path.resolve(__dirname, '../../python');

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

    it('reports on python/tea what `basedpyright` reports there, for the modules the scorer reads', async () => {
        const sources = readPackage(path.join(PYTHON, 'tea'));
        const checked = await checkPackage(sources, PYTHON);
        let ours;
        try {
            ours = checked.diagnostics();
        } finally {
            checked.dispose();
        }
        assert.ok(Object.keys(sources.modules).length > 10, 'the scorer reads python/tea');
        const cli = basedpyrightCli(PYTHON)
            .map((d) => ({ ...d, path: path.relative(path.join(PYTHON, 'tea'), d.file) }))
            .filter((d) => d.path in sources.modules);
        const key = (d: Pick<Diagnostic, 'path' | 'line' | 'character' | 'severity' | 'rule' | 'message'>) =>
            `${d.path}:${d.line}:${d.character} ${d.severity} ${d.rule} ${d.message}`;
        assert.deepEqual(ours.map(key).sort(), cli.map(key).sort());
    });
});

/** The `.py` files under `root`, test code excluded as `measure/scorer/trees.py` excludes it. */
function readPackage(root: string): Sources {
    const isTestCode = (rel: string) =>
        rel
            .replace(/\.py$/, '')
            .split('/')
            .some(
                (p) => p.endsWith('_test') || p.startsWith('test_') || ['testing', 'fixtures', 'conftest'].includes(p),
            );
    const modules: Record<string, string> = {};
    for (const rel of (fs.readdirSync(root, { recursive: true }) as string[]).sort()) {
        if (rel.endsWith('.py') && !isTestCode(rel)) modules[rel] = fs.readFileSync(path.join(root, rel), 'utf8');
    }
    return { package: path.basename(root), modules };
}

/** What `uv run basedpyright` reports, run in `directory`. */
function basedpyrightCli(directory: string) {
    const run = (): string => {
        try {
            return execFileSync('uv', ['run', '--quiet', 'basedpyright', '--outputjson'], {
                cwd: directory,
                encoding: 'utf8',
            });
        } catch (e) {
            // It exits 1 when it reports an error; its report is still the output.
            const stdout = (e as { stdout?: string }).stdout;
            if (stdout) return stdout;
            throw e;
        }
    };
    const report = JSON.parse(run()) as {
        generalDiagnostics: {
            file: string;
            range: { start: { line: number; character: number } };
            severity: Diagnostic['severity'];
            rule?: string;
            message: string;
        }[];
    };
    return report.generalDiagnostics.map((d) => ({
        file: d.file,
        line: d.range.start.line,
        character: d.range.start.character,
        severity: d.severity,
        rule: d.rule,
        message: d.message,
    }));
}
