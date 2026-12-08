/** A package's rows, from its sources. */

import { type Row, row } from './columns';
import { parts } from './parts';
import { type Sources, checkPackage } from './program';

/** A row per part, under the configuration `config` as `checkPackage` takes it. A package's score is the sum of its
 * rows' scores. */
export async function score(sources: Sources, config?: string): Promise<Row[]> {
    const checked = await checkPackage(sources, config);
    try {
        return parts(checked).map(row);
    } finally {
        checked.dispose();
    }
}
