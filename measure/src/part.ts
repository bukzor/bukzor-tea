import type { FunctionNode, NameNode } from '#pyright/parser/parseNodes';

import type { Reach } from './components';

/**
 * A function or method: the unit scored.
 *
 * `qualname` is `module.function` or `module.Class.method`, where `module` is the module's path in the package,
 * dotted, without `.py` (`Module.name` of `./program`). A nested function or lambda belongs to the part that
 * encloses it.
 *
 * `names` holds the qualnames of the package's definitions (functions, methods, classes, type aliases, module-level
 * names) that it names directly. A part does not name itself. `references` holds, for each name node under `node`
 * that names one or more of them, which: their union is `names`. `reach` is what the checker says of its control
 * flow beyond its syntax; syntax alone where it is absent.
 */
export interface Part {
    readonly qualname: string;
    readonly node: FunctionNode;
    readonly names: ReadonlySet<string>;
    readonly references: ReadonlyMap<NameNode, ReadonlySet<string>>;
    readonly reach?: Reach;
}
