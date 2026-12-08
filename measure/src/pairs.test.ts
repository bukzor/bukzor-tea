import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import * as fs from 'node:fs';
import * as os from 'node:os';
import * as path from 'node:path';
import { describe, it } from 'node:test';

import { PAIRS_FILE, SIDES, STATUSES, type Pair, loadPairs } from './pairs';

const SHA = /^[0-9a-f]{40}$/;

function hasPath(revision: string, file: string): boolean {
    return spawnSync('git', ['cat-file', '-e', `${revision}:${file}`], { cwd: __dirname }).status === 0;
}

describe('the real pairs', () => {
    it('has pairs with distinct ids', () => {
        const pairs = loadPairs();
        assert.ok(pairs.length, PAIRS_FILE);
        assert.equal(new Set(pairs.map((p) => p.id)).size, pairs.length);
    });

    it('names full SHAs and known values', () => {
        for (const p of loadPairs()) {
            assert.match(p.before, SHA, p.id);
            assert.match(p.after, SHA, p.id);
            assert.notEqual(p.before, p.after, p.id);
            assert.ok(SIDES.includes(p.simpler), p.id);
            assert.ok(STATUSES.includes(p.status), p.id);
            assert.ok(p.words && p.recordedIn, p.id);
        }
    });

    it('has the package at both revisions', () => {
        for (const p of loadPairs()) {
            assert.ok(hasPath(p.before, p.path), `${p.id} ${p.before}`);
            assert.ok(hasPath(p.after, p.path), `${p.id} ${p.after}`);
        }
    });
});

describe('loadPairs', () => {
    const HEADER = 'id\tbefore\tafter\tpath\tsimpler\twords\trecorded_in\tstatus\tnote';

    function load(text: string): readonly Pair[] {
        const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'pairs-'));
        try {
            fs.writeFileSync(path.join(dir, 'pairs.tsv'), text);
            return loadPairs(path.join(dir, 'pairs.tsv'));
        } finally {
            fs.rmSync(dir, { recursive: true });
        }
    }

    it('reads a row per pair under the header, quotes literal, a blank line skipped', () => {
        const pairs = load(`${HEADER}\r\nx\ta\tb\tp\tafter\t"say" it\tr\topen\tn\r\n\n`);
        assert.deepEqual(pairs, [
            {
                id: 'x',
                before: 'a',
                after: 'b',
                path: 'p',
                simpler: 'after',
                words: '"say" it',
                recordedIn: 'r',
                status: 'open',
                note: 'n',
            },
        ]);
    });

    it('refuses an unknown header, a short row, or an unknown side or status', () => {
        assert.throws(() => load(HEADER.replace('note', 'notes') + '\n'), /header/);
        assert.throws(() => load(`${HEADER}\nx\ta\tb\tp\tafter\tw\tr\topen\n`), /9 fields/);
        assert.throws(() => load(`${HEADER}\nx\ta\tb\tp\tlater\tw\tr\topen\tn\n`), /simpler/);
        assert.throws(() => load(`${HEADER}\nx\ta\tb\tp\tafter\tw\tr\tdone\tn\n`), /status/);
    });
});
