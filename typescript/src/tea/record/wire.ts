/** The wire: how a value is written as data, JSON's values, and read back. */

import { AssertionError, Placed, repr } from "../core/core.ts";

export type Data = null | boolean | number | string | readonly Data[] | { readonly [field: string]: Data };

/**
 * A class the wire builds an instance of: its constructor takes its fields, in
 * order, and nothing else (unit 001), as Python's `kind(**fields)` takes them
 * by name.
 */
export type Kind = new (...fields: readonly unknown[]) => object;

/**
 * Whether `form` is a class: a function written `class`. Python's
 * `isinstance(form, type)`; a TypeScript class is a function, as a function is.
 */
export function isClass(form: unknown): form is Kind {
  return typeof form === "function" && Function.prototype.toString.call(form).startsWith("class");
}

function isMapping(data: unknown): data is { readonly [field: string]: unknown } {
  return typeof data === "object" && data !== null && !Array.isArray(data);
}

/**
 * The classes a trace's values may be built of, each by its bare name; and, by
 * index, the vocabulary what is at each place is read in, which beyond them is
 * this one. So a place names its part's vocabulary (`places: [first,
 * second]`), and two parts' classes of one name are told apart by place.
 * Given as an object (`{ Point }`), kept as a map: a trace's name is never read
 * as an object's own, as `constructor` would be. Typed `Function`, as a
 * constructor of fields of any type is no `Kind` to the checker, and asserted.
 */
export class Vocabulary {
  readonly classes: ReadonlyMap<string, Kind>;
  readonly places: readonly Vocabulary[];

  constructor(classes: { readonly [name: string]: Function }, places: readonly Vocabulary[] = []) {
    this.classes = new Map(
      Object.entries(classes).map(([name, form]) => {
        if (!isClass(form)) throw new AssertionError(`${name} is no class`);
        return [name, form];
      }),
    );
    this.places = places;
  }
}

/**
 * The classes the `modules` export (`import * as ask from "./ask.ts"`), by
 * bare name. Two different classes of one name are an error.
 */
export function vocabulary(...modules: readonly object[]): Vocabulary {
  const known: { [name: string]: Function } = {};
  for (const module of modules) {
    for (const form of Object.values(module)) {
      if (!isClass(form)) continue;
      const seen = Object.hasOwn(known, form.name) ? known[form.name] : undefined;
      if (seen !== undefined && seen !== form) {
        throw new Error(
          `two classes are named ${form.name}, in two of the modules given: read ` +
            "each part's by its place, `new Vocabulary(classes, [first, second])`, " +
            "which reads only a value kept in its place; or rename one",
        );
      }
      known[form.name] = form;
    }
  }
  return new Vocabulary(known);
}

/**
 * `value` as data: an array as a list, a class as an object of its bare name
 * to `null`, and a class's instance as an object of its class's name to an
 * object of its fields.
 */
export function encode(value: unknown): Data {
  if (value === null || typeof value === "boolean" || typeof value === "string") {
    return value;
  } else if (typeof value === "number" && Number.isInteger(value)) {
    return value;
  } else if (Array.isArray(value)) {
    return value.map((item: unknown) => encode(item));
  } else if (isClass(value)) {
    return { [value.name]: null };
  } else if (
    typeof value === "object" &&
    Object.prototype.toString.call(value) === "[object Object]" &&
    isClass(value.constructor)
  ) {
    const fields = Object.entries(value).map(([field, item]: [string, unknown]) => [field, encode(item)]);
    return { [value.constructor.name]: Object.fromEntries(fields) };
  } else {
    throw new AssertionError(
      `${String(value)}: the wire writes null, a boolean, an integer, a string, ` +
        "an array, a class or a class's instance, and nothing else",
    );
  }
}

/**
 * `data`, as one line of JSON, as Python's `json.dumps` writes it: `", "` and
 * `": "` between items, and every character past ASCII escaped.
 */
export function dumps(data: Data): string {
  if (Array.isArray(data)) {
    return `[${data.map(dumps).join(", ")}]`;
  } else if (isMapping(data)) {
    const fields = Object.entries(data).map(([field, item]) => `${dumps(field)}: ${dumps(item)}`);
    return `{${fields.join(", ")}}`;
  } else {
    return JSON.stringify(data).replace(
      /[\u0080-￿]/g,
      (c) => `\\u${c.charCodeAt(0).toString(16).padStart(4, "0")}`,
    );
  }
}

/**
 * The class `known` reads `name` as: its own of that name, or else the one
 * class its places' vocabularies read it as, at any depth. So what a part
 * defines, in no place, as the world gives a part's event to the whole, is
 * read as that part's class.
 */
export function knownAs(name: string, known: Vocabulary): Kind {
  const [kind, ...more] = kinds(name, known);
  if (kind === undefined) {
    throw new Error(
      `a trace holds ${name}, which is not a known class: add the module that ` +
        "defines it to the vocabulary",
    );
  } else if (more.length > 0) {
    throw new Error(
      `a trace holds ${name} in no place, which ${1 + more.length} parts define ` +
        "as different classes: it cannot be told whose; rename one",
    );
  }
  return kind;
}

/**
 * Each class `known` may read `name` as: its own of that name, or else each
 * that its places' vocabularies may, at any depth.
 */
export function kinds(name: string, known: Vocabulary): Set<Kind> {
  const own = known.classes.get(name);
  return own !== undefined ? new Set([own]) : new Set(known.places.flatMap((place) => [...kinds(name, place)]));
}

/**
 * The value `data` writes, as `encode` writes it; a list is read as an array.
 * An instance is built only of a class `known` reads its name as (`knownAs`),
 * by its constructor given every field, in order (`build`). A class is read as
 * the class `known` reads its name as. An instance's fields are read in the
 * vocabulary `known` gives for its place, if it is at one.
 */
export function decode(data: unknown, known: Vocabulary): unknown {
  if (data === null || typeof data === "boolean" || typeof data === "string") {
    return data;
  } else if (typeof data === "number" && Number.isInteger(data)) {
    return data;
  } else if (Array.isArray(data)) {
    return data.map((item: unknown) => decode(item, known));
  } else if (isMapping(data) && Object.keys(data).length === 1) {
    const [name, values] = Object.entries(data)[0] ?? [];
    if (name === undefined) throw new AssertionError(JSON.stringify(data));
    const kind = knownAs(name, known);
    if (values === null) return kind;
    if (!isMapping(values)) throw new AssertionError(JSON.stringify(data));
    const place = values["place"];
    const inner =
      kind === Placed && typeof place === "number" ? (known.places[place] ?? known) : known;
    return build(kind, values, inner);
  } else {
    throw new AssertionError(JSON.stringify(data));
  }
}

/**
 * An instance of `kind`, its constructor given each of `fields` read in
 * `known`, in order: TypeScript has no keyword arguments. So the instance must
 * hold just those fields, in that order, each as given: one with a field its
 * constructor does not take, or takes in another order, is not read back.
 */
export function build(kind: Kind, fields: { readonly [field: string]: unknown }, known: Vocabulary): object {
  const given = Object.entries(fields).map(([field, data]): [string, unknown] => [field, decode(data, known)]);
  const built = new kind(...given.map(([, value]) => value));
  const held = Object.entries(built);
  const asGiven = (entry: readonly [string, unknown], i: number) =>
    given[i]?.[0] === entry[0] && given[i]?.[1] === entry[1];
  if (held.length !== given.length || !held.every(asGiven)) {
    throw new Error(
      `${kind.name}'s constructor does not take its fields, in order, as a trace ` +
        `writes them: given ${JSON.stringify(fields)}, it built ${repr(built)}`,
    );
  }
  return built;
}

/** `a` and `b` are written the same. So `true` is not `1`. */
export function same(a: unknown, b: unknown): boolean {
  return dumps(encode(a)) === dumps(encode(b));
}
