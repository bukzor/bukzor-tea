import type { NameNode, ParseNode } from '#pyright/parser/parseNodes';

import type { Reach, Scope } from './components';
import type { Poly } from './poly';
import type { Untold } from './untold';

/**
 * A function, method or lambda, wherever it stands: the unit scored. A nested one is a part of its own, and its code
 * none of the part around it.
 *
 * `qualname` is Python's `__qualname__` after `module`, the module's path in the package, dotted, without `.py`
 * (`Module.name` of `./program`): `module.function`, `module.Class.method`, `module.function.<locals>.nested`,
 * `module.<lambda>`.
 *
 * `names` holds the qualnames of the package's definitions (functions, methods, classes, type aliases, module-level
 * names, nested functions and classes) that its own code names directly: under `node`, outside a nested part. A
 * part does not name itself. `references` holds, for each name node of its own code that names one or more of them,
 * which: their union is `names`. `lookups` holds, for each node of its own code that makes them, the lookups a reader resolves outside the package's definitions: a member outside the package that a
 * name names (`builtins.str.strip`, `json.loads`), and a position read in a value of a fixed-length tuple type
 * (`Page[0]`, its type as the checker prints it). `reach` is what the checker says of its control flow beyond its syntax; syntax alone where
 * it is absent. `contracts` holds the hidden contract of each function of the package that has one, by its qualname
 * (`./contracts`); none where it is absent. `untold` holds each place in its own code that leaves its reader a fact to
 * find elsewhere (`./untold`); none where it is absent.
 */
export interface Part {
    readonly qualname: string;
    readonly node: Scope;
    readonly names: ReadonlySet<string>;
    readonly references: ReadonlyMap<NameNode, ReadonlySet<string>>;
    readonly lookups: ReadonlyMap<ParseNode, ReadonlySet<string>>;
    readonly reach?: Reach;
    readonly contracts?: ReadonlyMap<string, Poly>;
    readonly untold?: readonly Untold[];
}
