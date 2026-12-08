/** A package's rows, from its sources. */

import { DiagnosticCategory } from '#pyright/common/diagnostic';

import { type Row, row } from './columns';
import { parts } from './parts';
import { type CheckedPackage, type Sources, checkPackage } from './program';

/** A row per part, under the configuration `config` as `checkPackage` takes it. A package's score is the sum of its
 * rows' scores. */
export async function score(sources: Sources, config?: string): Promise<Row[]> {
    const checked = await checkPackage(sources, config);
    try {
        refuseSyntaxErrors(checked);
        return parts(checked).map(row);
    } finally {
        checked.dispose();
    }
}

/** Throws a `SyntaxError` naming the first syntax error of each module that has one. Pyright scores the tree it
 * recovers from a syntax error, whose counts no reader would recognise; `ast`, the reference's parser, refuses it. */
function refuseSyntaxErrors(checked: CheckedPackage): void {
    const errors = checked.modules.flatMap((m) => {
        const parsing = checked.program.getSourceFileInfo(m.uri)?.sourceFile.getParseDiagnostics() ?? [];
        const first = parsing.find((d) => d.category === DiagnosticCategory.Error);
        return first ? [`${m.path}:${first.range.start.line + 1}: ${first.message}`] : [];
    });
    if (errors.length) throw new SyntaxError(errors.join('\n'));
}
