import type { FunctionNode } from '#pyright/parser/parseNodes';

/**
 * A function or method: the unit scored.
 *
 * `qualname` is `module.function` or `module.Class.method`, where `module` is the module's path in the package,
 * dotted, without `.py` (`Module.name` of `./program`). A nested function or lambda belongs to the part that
 * encloses it.
 *
 * `names` holds the qualnames of the package's definitions (functions, methods, classes, type aliases, module-level
 * names) that it names directly. A part does not name itself.
 */
export interface Part {
    readonly qualname: string;
    readonly node: FunctionNode;
    readonly names: ReadonlySet<string>;
}
