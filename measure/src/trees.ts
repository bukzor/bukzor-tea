/** A package's sources and the directory configuring its program, read from a directory or from git at a revision. */

import { execFileSync } from 'node:child_process';
import * as fs from 'node:fs';
import * as os from 'node:os';
import * as path from 'node:path';

import type { Sources } from './program';

/** Names of modules that hold what tests are written with. */
export const TEST_SUPPORT: ReadonlySet<string> = new Set(['testing', 'fixtures', 'conftest']);

/**
 * Gives `use` a tree's sources, test code excluded (`isTestCode`), and the directory that configures its program: the
 * directory holding the package, with its `pyproject.toml` (`checkPackage`'s `config`).
 *
 * `spec` is a directory, or `REV:PATH` as git reads it from `cwd`: `PATH` is relative to the repository's root unless
 * it starts `./` or `../`. A directory that exists is read as a directory, even with a `:` in its name. A revision's
 * directory holding the package is read from git to a temporary directory, which is removed once `use` settles.
 */
export async function withTree<T>(
    spec: string,
    cwd: string,
    use: (sources: Sources, config: string) => Promise<T>,
): Promise<T> {
    const directory = path.resolve(cwd, spec);
    if (fs.statSync(directory, { throwIfNoEntry: false })?.isDirectory()) {
        return use(readDirectory(directory), path.dirname(fs.realpathSync(directory)));
    }
    const colon = spec.indexOf(':');
    const [revision, tree] = [spec.slice(0, colon), spec.slice(colon + 1)];
    if (colon < 1 || !tree) throw new Error(`${spec}: neither a directory nor REV:PATH`);
    const git = (dir: string, ...args: string[]) =>
        execFileSync('git', args, { cwd: dir, maxBuffer: 1 << 30, stdio: ['pipe', 'pipe', 'pipe'] });
    const top = git(cwd, 'rev-parse', '--show-toplevel').toString().trim();
    const relative = /^\.\.?\//.test(tree) ? path.relative(top, path.resolve(fs.realpathSync(cwd), tree)) : tree;
    const [holder, name] = [path.posix.dirname(relative), path.posix.basename(relative)];
    const temporary = fs.mkdtempSync(path.join(os.tmpdir(), 'measure-tree-'));
    try {
        const archive = git(top, 'archive', '--format=tar', `${revision}:${holder === '.' ? '' : holder}`);
        execFileSync('tar', ['-x', '-C', temporary], { input: archive });
        if (!fs.statSync(path.join(temporary, name), { throwIfNoEntry: false })?.isDirectory()) {
            throw new Error(`${spec}: ${revision} holds no directory ${relative}`);
        }
        return await use(readDirectory(path.join(temporary, name)), temporary);
    } finally {
        fs.rmSync(temporary, { recursive: true });
    }
}

/** The package's import name is the directory's name. */
export function readDirectory(directory: string): Sources {
    const root = fs.realpathSync(directory);
    const files = fs
        .readdirSync(root, { recursive: true, encoding: 'utf8' })
        .map((file) => file.split(path.sep).join('/'))
        .filter((file) => file.endsWith('.py') && !isTestCode(file) && fs.statSync(path.join(root, file)).isFile())
        .sort();
    return {
        package: path.basename(root),
        modules: Object.fromEntries(files.map((file) => [file, fs.readFileSync(path.join(root, file), 'utf8')])),
    };
}

/**
 * A test (`*_test.py`, `test_*.py`), or test support by its name (`TEST_SUPPORT`), as a module or as a namespace
 * holding it: `testing.py`, and `testing/*`. Test code is no part of the design a reader resolves, so moving a fixture
 * out of a test changes no score.
 */
export function isTestCode(file: string): boolean {
    return file
        .replace(/\.py$/, '')
        .split('/')
        .some((name) => name.endsWith('_test') || name.startsWith('test_') || TEST_SUPPORT.has(name));
}
