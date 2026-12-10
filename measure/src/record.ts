/**
 * Records what each case of `../test/examples/` is expected to give. A case is a directory holding a `pyproject.toml`
 * and one package, its only subdirectory. Beside them this writes, never by hand:
 *
 * - `diagnostics.json`: what the basedpyright CLI at the pin (`../pyright/version`, the npm package of that version)
 *   reports, run in the case's directory, reduced to what a comparison needs: the file (relative to the package's
 *   root), the range (counting from 0), the rule and the severity.
 * - `rows.json`: the scorer's rows (`score`) for the package as `withTree` reads it, test code excluded, each with the
 *   qualnames its part names (`parts`), which a row counts but does not hold, and its untold facts, each with its
 *   line; or the error `score` raised.
 *
 * Each is a JSON list, an element per line, so a change is reviewed as a diff.
 *
 *     pnpm run record:examples [CASE...]   # from measure/; every case by default
 */

import { execFileSync } from 'node:child_process';
import * as fs from 'node:fs';
import * as path from 'node:path';

import * as AnalyzerNodeInfo from '#pyright/analyzer/analyzerNodeInfo';
import { convertOffsetToPosition } from '#pyright/common/positionUtils';
import type { ParseNode } from '#pyright/parser/parseNodes';

import { parts } from './parts';
import { Poly } from './poly';
import { type Sources, checkPackage } from './program';
import { score } from './score';
import { withTree } from './trees';

const MEASURE = path.resolve(__dirname, '..');
const EXAMPLES = path.join(MEASURE, 'test/examples');

/** Every case under `EXAMPLES`, in order of path. */
function cases(): string[] {
    return (fs.readdirSync(EXAMPLES, { recursive: true, encoding: 'utf8' }) as string[])
        .filter((file) => path.basename(file) === 'pyproject.toml')
        .map((file) => path.join(EXAMPLES, path.dirname(file)))
        .sort();
}

/** A case's package: its only subdirectory. */
function packageOf(dir: string): string {
    const [only, ...more] = fs.readdirSync(dir, { withFileTypes: true }).filter((e) => e.isDirectory());
    if (!only || more.length) throw new Error(`${dir}: not one package`);
    return path.join(dir, only.name);
}

/** Runs the basedpyright CLI at the pin, from `cwd`; refuses one that reports another version. */
function pinnedCli(): (cwd: string, ...args: string[]) => string {
    const pin = fs.readFileSync(path.join(MEASURE, 'pyright/version'), 'utf8').trim();
    const run = (cwd: string, ...args: string[]) => {
        try {
            return execFileSync('pnpm', ['--silent', 'dlx', `basedpyright@${pin}`, ...args], {
                cwd,
                encoding: 'utf8',
                maxBuffer: 1 << 30,
                stdio: ['ignore', 'pipe', 'pipe'],
            });
        } catch (error) {
            const { status, stdout, stderr } = error as { status: number; stdout: string; stderr: string };
            if (status === 1) return stdout; // 1: it reported an error
            throw new Error(`${cwd}: basedpyright exited ${status}\n${stderr}`);
        }
    };
    const version = run(MEASURE, '--version');
    if (!version.startsWith(`basedpyright ${pin}\n`))
        throw new Error(`basedpyright is not at the pin ${pin}: ${version}`);
    return run;
}

interface CliDiagnostic {
    readonly file: string;
    readonly range: { start: { line: number; character: number }; end: { line: number; character: number } };
    readonly rule?: string;
    readonly severity: string;
}

function diagnostics(cli: ReturnType<typeof pinnedCli>, dir: string): unknown[] {
    const report = JSON.parse(cli(dir, '--outputjson')) as { generalDiagnostics: CliDiagnostic[] };
    const root = packageOf(dir);
    return sortedByText(
        report.generalDiagnostics.map((d) => ({
            path: path.relative(root, d.file).split(path.sep).join('/'),
            range: {
                start: { line: d.range.start.line, character: d.range.start.character },
                end: { line: d.range.end.line, character: d.range.end.character },
            },
            rule: d.rule ?? null,
            severity: d.severity,
        })),
    );
}

async function rows(dir: string): Promise<unknown[]> {
    return withTree(packageOf(dir), MEASURE, async (sources: Sources, config: string) => {
        let scored;
        try {
            scored = await score(sources, config);
        } catch (error) {
            return [{ error: `${(error as Error).name}: ${(error as Error).message}` }]; // a refutation too: recorded
        }
        const checked = await checkPackage(sources, config);
        try {
            const named = parts(checked);
            const reader = AnalyzerNodeInfo.getInfoReader(checked.program);
            return scored.map((row, i) => {
                const part = named[i]!;
                if (part.qualname !== row.qualname) throw new Error(`${dir}: ${part.qualname} is not ${row.qualname}`);
                return {
                    qualname: row.qualname,
                    score: row.score,
                    columns: row.columns,
                    names: [...part.names].sort(),
                    untold: (part.untold ?? [])
                        .map((u) => ({ line: lineOf(u.node, reader), what: u.what }))
                        .sort((a, b) => a.line - b.line || a.what.localeCompare(b.what))
                        .map((u) => `${u.line}: ${u.what}`),
                };
            });
        } finally {
            checked.dispose();
        }
    });
}

/** The line of a node in its module, from 1. */
function lineOf(node: ParseNode, reader: AnalyzerNodeInfo.AnalyzerNodeInfoReader): number {
    return convertOffsetToPosition(node.start, AnalyzerNodeInfo.getFileInfo(node, reader).lines).line + 1;
}

/** As Python's `json.dumps`: `", "` between items, `": "` after a key, non-ASCII kept; a `Poly` as its `toJSON`. */
function text(value: unknown): string {
    if (value instanceof Poly) return text(value.toJSON());
    if (Array.isArray(value)) return `[${value.map(text).join(', ')}]`;
    if (value !== null && typeof value === 'object') {
        return `{${Object.entries(value)
            .map(([k, v]) => `${JSON.stringify(k)}: ${text(v)}`)
            .join(', ')}}`;
    }
    return JSON.stringify(value);
}

function sortedByText(items: unknown[]): unknown[] {
    return items
        .map((item) => [text(item), item] as const)
        .sort(([a], [b]) => (a < b ? -1 : a > b ? 1 : 0))
        .map(([, item]) => item);
}

function write(file: string, items: readonly unknown[]): void {
    fs.writeFileSync(file, items.length ? `[\n${items.map(text).join(',\n')}\n]\n` : '[]\n');
}

async function main(argv: readonly string[]): Promise<void> {
    const cli = pinnedCli();
    for (const dir of argv.length ? argv.map((arg) => path.resolve(arg)) : cases()) {
        write(path.join(dir, 'diagnostics.json'), diagnostics(cli, dir));
        write(path.join(dir, 'rows.json'), await rows(dir));
        process.stdout.write(`${path.relative(EXAMPLES, dir)}\n`);
    }
}

if (require.main === module) {
    main(process.argv.slice(2)).catch((error: Error) => {
        process.stderr.write(`${error.stack ?? error}\n`);
        process.exitCode = 1;
    });
}
