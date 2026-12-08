import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import * as fs from 'node:fs';
import * as os from 'node:os';
import * as path from 'node:path';
import { after, before, describe, it } from 'node:test';

import { isTestCode, readDirectory, withTree } from './trees';

function write(root: string, files: Record<string, string>): void {
    for (const [name, text] of Object.entries(files)) {
        fs.mkdirSync(path.dirname(path.join(root, name)), { recursive: true });
        fs.writeFileSync(path.join(root, name), text);
    }
}

describe('readDirectory', () => {
    it('reads the modules by relative path without test code', () => {
        const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'trees-'));
        try {
            write(path.join(tmp, 'pkg'), {
                'a.py': 'A = 1',
                'sub/b.py': 'B = 1',
                'a_test.py': '',
                'fixtures.py': '',
                'notes.md': 'N',
            });
            assert.deepEqual(readDirectory(path.join(tmp, 'pkg')), {
                package: 'pkg',
                modules: { 'a.py': 'A = 1', 'sub/b.py': 'B = 1' },
            });
        } finally {
            fs.rmSync(tmp, { recursive: true });
        }
    });
});

describe('isTestCode', () => {
    it('takes tests and test support by name', () => {
        for (const p of ['a_test.py', 'test_b.py', 'testing.py', 'fixtures.py', 'sub/conftest.py']) {
            assert.ok(isTestCode(p), p);
        }
        assert.ok(!isTestCode('a.py'));
    });

    it('takes a test support namespace whole', () => {
        assert.ok(isTestCode('testing/__init__.py'));
        assert.ok(isTestCode('testing/worlds/host.py'));
        assert.ok(!isTestCode('host/world.py'));
    });

    it('reads no imports', () => {
        assert.ok(!isTestCode('host_refused.py'));
    });
});

describe('withTree', () => {
    /** A repository whose commit holds `proj/pyproject.toml` and `proj/pkg/`, and whose working tree differs. */
    let repo: string;
    const COMMITTED = {
        'proj/pyproject.toml': '[tool.pyright]\n',
        'proj/pkg/a.py': 'A = 1\n',
        'proj/pkg/a_test.py': '',
    };

    before(() => {
        repo = fs.realpathSync(fs.mkdtempSync(path.join(os.tmpdir(), 'trees-repo-')));
        const git = (...args: string[]) =>
            execFileSync('git', ['-c', 'user.name=t', '-c', 'user.email=t@t', '-c', 'commit.gpgsign=false', ...args], {
                cwd: repo,
                stdio: 'pipe',
            });
        git('init', '-q', '.');
        write(repo, COMMITTED);
        git('add', '.');
        git('commit', '-q', '--no-verify', '-m', 'c');
        write(repo, { 'proj/pyproject.toml': '# changed\n', 'proj/pkg/a.py': 'A = 2\n', 'proj/pkg/b.py': '' });
    });

    after(() => fs.rmSync(repo, { recursive: true }));

    /** What `use` is given: the sources, and the configuration's `pyproject.toml` and where it is. */
    function seen(spec: string, cwd: string) {
        return withTree(spec, cwd, async (sources, config) => ({
            sources,
            config,
            pyproject: fs.readFileSync(path.join(config, 'pyproject.toml'), 'utf8'),
        }));
    }

    it('reads a directory as it stands, configured by the directory holding it', async () => {
        const { sources, config, pyproject } = await seen('proj/pkg', repo);
        assert.deepEqual(sources, { package: 'pkg', modules: { 'a.py': 'A = 2\n', 'b.py': '' } });
        assert.equal(config, path.join(repo, 'proj'));
        assert.equal(pyproject, '# changed\n');
    });

    it('reads a revision from git, configured by the directory holding it at that revision', async () => {
        const { sources, config, pyproject } = await seen('HEAD:proj/pkg', repo);
        assert.deepEqual(sources, { package: 'pkg', modules: { 'a.py': 'A = 1\n' } });
        assert.equal(pyproject, '[tool.pyright]\n');
        assert.ok(!fs.existsSync(config), 'the revision is removed after');
    });

    it('reads a revision relative to cwd when the path starts ./ or ../', async () => {
        const fromProj = await seen('HEAD:./pkg', path.join(repo, 'proj'));
        const fromPkg = await seen('HEAD:../pkg', path.join(repo, 'proj/pkg'));
        assert.deepEqual(fromProj.sources, { package: 'pkg', modules: { 'a.py': 'A = 1\n' } });
        assert.deepEqual(fromPkg.sources, fromProj.sources);
    });

    it('refuses a path the revision does not hold', async () => {
        await assert.rejects(seen('HEAD:proj/nothing', repo), /HEAD:proj\/nothing/);
    });
});
