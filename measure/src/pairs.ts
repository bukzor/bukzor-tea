/** The labelled pairs: two revisions of a package, and the simpler one. */

import * as fs from 'node:fs';
import * as path from 'node:path';

export const PAIRS_FILE = path.resolve(__dirname, '../pairs.tsv');

export const SIDES = ['before', 'after'] as const;
export const STATUSES = ['open', 'agrees', 'defect', 'question'] as const;
export type Side = (typeof SIDES)[number];
export type Status = (typeof STATUSES)[number];

/**
 * Two revisions of the package at `path`, and the owner's judgment of them.
 *
 * `before` and `after` are full commit SHAs. `simpler` names the one the owner judged simpler. `words` quotes the
 * owner, and `recordedIn` says where those words are on record. `status` is `open` until calibration rules it:
 * `agrees` (the scorer ranks it as the owner did), `defect` (of the scorer) or `question` (for the owner). `note` says
 * how the revisions were chosen.
 */
export interface Pair {
    readonly id: string;
    readonly before: string;
    readonly after: string;
    readonly path: string;
    readonly simpler: Side;
    readonly words: string;
    readonly recordedIn: string;
    readonly status: Status;
    readonly note: string;
}

/** The file's columns, in order. */
const HEADER = ['id', 'before', 'after', 'path', 'simpler', 'words', 'recorded_in', 'status', 'note'];

/** Read the pairs from a TSV with this header row; quotes are literal, blank lines skipped. */
export function loadPairs(file: string = PAIRS_FILE): readonly Pair[] {
    const [header, ...rows] = fs
        .readFileSync(file, 'utf8')
        .split(/\r?\n/)
        .filter((line) => line !== '')
        .map((line) => line.split('\t'));
    if (header?.join('\t') !== HEADER.join('\t')) throw new Error(`${file}: the header is not ${HEADER.join(' ')}`);
    return rows.map((fields) => {
        const [id, before, after, tree, simpler, words, recordedIn, status, note] = fields;
        if (fields.length !== HEADER.length || note === undefined) {
            throw new Error(`${file}: ${HEADER.length} fields wanted: ${fields.join('\t')}`);
        }
        if (!isOneOf(SIDES, simpler)) throw new Error(`${file}: ${id}: simpler is ${simpler}, not one of ${SIDES}`);
        if (!isOneOf(STATUSES, status)) throw new Error(`${file}: ${id}: status is ${status}, not one of ${STATUSES}`);
        return { id, before, after, path: tree, simpler, words, recordedIn, status, note } as Pair;
    });
}

function isOneOf<T extends string>(values: readonly T[], value: string | undefined): value is T {
    return (values as readonly (string | undefined)[]).includes(value);
}
