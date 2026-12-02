// The spec's Data: every value that crosses a port, and every value in a trace.
// See spec/README.md, "Data".

/**
 * JSON without floats. A number is an integer within +/-(2**53 - 1); nothing
 * here checks that, because a trace that breaks it fails spec/validate-trace.py.
 */
export type Data =
  | null
  | boolean
  | number
  | string
  | readonly Data[]
  | { readonly [key: string]: Data };

type Dict = { readonly [key: string]: Data };

/**
 * The spec's equality: the same kind of JSON value, then the same value, item
 * by item for a list, key by key in any order for a dict. `true` is not `1`.
 */
export function equal(a: Data, b: Data): boolean {
  if (typeof a !== "object" || a === null || typeof b !== "object" || b === null) {
    return a === b;
  }
  if (Array.isArray(a) || Array.isArray(b)) {
    if (!Array.isArray(a) || !Array.isArray(b) || a.length !== b.length) return false;
    const bs: readonly Data[] = b;
    return (a as readonly Data[]).every((item, i) => equal(item, bs[i]!));
  }
  const [x, y] = [a as Dict, b as Dict];
  const keys = Object.keys(x);
  return (
    keys.length === Object.keys(y).length &&
    keys.every((key) => Object.hasOwn(y, key) && equal(x[key]!, y[key]!))
  );
}
