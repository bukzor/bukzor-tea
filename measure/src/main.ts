/**
 * The commands: `score TREE`, `compare OLD NEW`, `calibrate [PAIRS]`, run as `pnpm -s scorer COMMAND...` from
 * `measure/` (`../package.json`), so paths are relative to `measure/`.
 *
 * A tree is a directory, or `REV:PATH` read from git (`withTree` of `./trees`).
 */

import { type Judgment, judge, measure, right, tally } from './calibrate';
import type { Row } from './columns';
import { type Comparison, compare, heaviest } from './compare';
import { PAIRS_FILE, loadPairs } from './pairs';
import { Poly } from './poly';
import { score } from './score';
import { withTree } from './trees';

export const USAGE = [
    'usage: pnpm -s scorer score TREE',
    '       pnpm -s scorer compare OLD NEW',
    '       pnpm -s scorer calibrate [PAIRS]',
].join('\n');

/** The lines a command prints; a call that is no command rejects, with `USAGE`. */
export async function main(argv: readonly string[], cwd: string): Promise<string[]> {
    const [command, ...args] = argv;
    const scoreTree = (spec: string) => withTree(spec, cwd, score);
    if (command === 'score' && args.length === 1) {
        return [...formatScore(await scoreTree(args[0]!))];
    } else if (command === 'compare' && args.length === 2) {
        return [...formatComparison(compare(await scoreTree(args[0]!), await scoreTree(args[1]!)))];
    } else if (command === 'calibrate' && args.length <= 1) {
        const judgments: Judgment[] = [];
        for (const pair of loadPairs(args[0] ?? PAIRS_FILE)) {
            const before = await scoreTree(`${pair.before}:${pair.path}`);
            judgments.push(judge(pair, before, await scoreTree(`${pair.after}:${pair.path}`)));
        }
        return [...formatCalibration(judgments)];
    }
    throw new Error(USAGE);
}

/** A row per part, heaviest first, each column shown; then the summary. */
export function* formatScore(rows: Iterable<Row>): Generator<string> {
    const sorted = [...rows].sort(byWeight);
    const names = Object.keys(sorted[0]?.columns ?? {});
    yield ['score', ...names, 'part'].join('  ');
    for (const row of sorted) {
        const cells = [cell(row.score, 'score'), ...names.map((name) => cell(measure(row.columns, name), name))];
        yield [...cells, row.qualname].join('  ');
    }
    yield `parts=${sorted.length} total=${sorted.reduce((sum, row) => sum.plus(row.score), Poly.ZERO)} ${top(sorted)}`;
}

/** Each changed part, largest change first; the totals; the heaviest parts; and the flag, if raised. */
export function* formatComparison(result: Comparison): Generator<string> {
    yield ['  old', '  new', 'delta', 'part'].join('  ');
    for (const change of result.changes) {
        const [old, new_] = [change.old ?? '', change.new ?? ''].map((score) => String(score).padStart(5));
        yield `${old}  ${new_}  ${signed(change.delta).padStart(5)}  ${change.qualname}`;
    }
    yield `total ${result.oldTotal} -> ${result.newTotal} (${signed(result.newTotal.minus(result.oldTotal))})`;
    yield `${top([result.oldHeaviest])} -> ${top([result.newHeaviest])}`;
    if (result.shifted) yield 'FLAG: score moved between parts; the heaviest part is no lighter';
}

/** Per pair, each measure at both revisions, `+` where it ranks the pair in the owner's direction; then, per measure,
 * the pairs it ranks rightly. */
export function* formatCalibration(judgments: readonly Judgment[]): Generator<string> {
    for (const judgment of judgments) {
        yield `${judgment.pair.id}  (simpler: ${judgment.pair.simpler})`;
        for (const [name, isRight] of Object.entries(right(judgment))) {
            const [before, after] = [judgment.before, judgment.after].map((m) => String(measure(m, name)).padStart(6));
            yield `  ${isRight ? '+' : '-'} ${name.padStart(12)}  ${before} -> ${after}`;
        }
    }
    yield `rightly ranked, of ${judgments.length} pairs:`;
    for (const [name, count] of Object.entries(tally(judgments))) yield `  ${name.padStart(12)}  ${count}`;
}

/** Heaviest first as the units grow (`Poly.order`); of equals, by qualname; of those, in the order given. */
function byWeight(a: Row, b: Row): number {
    return Poly.order(b.score, a.score) || (a.qualname < b.qualname ? -1 : a.qualname > b.qualname ? 1 : 0);
}

function cell(value: Poly, name: string): string {
    return String(value).padStart(name.length);
}

/** As Python formats an integer with `+`: its sign always, that of its leading term. */
function signed(value: Poly): string {
    return String(value).startsWith('-') ? String(value) : `+${value}`;
}

function top(rows: Iterable<Row | undefined>): string {
    const found = heaviest([...rows].filter((row) => row !== undefined));
    return found ? `heaviest=${found.score} ${found.qualname}` : 'heaviest=none';
}

if (require.main === module) {
    main(process.argv.slice(2), process.cwd()).then(
        (lines) => process.stdout.write(lines.map((line) => `${line}\n`).join('')),
        (error: Error) => {
            process.stderr.write(`${error.message === USAGE ? USAGE : (error.stack ?? error)}\n`);
            process.exitCode = 1;
        },
    );
}
