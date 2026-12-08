/**
 * The two kinds of machine, and what their events and subscriptions are.
 *
 * A tea machine, `Machine`, is the one shape of a program and of its stateful
 * parts: `spec/README.md`, "A program". A mealy machine, `Mealy`, is what a
 * subscription is: a state and a step, with no view and no subscriptions.
 *
 * An event is a value, an instance of a class, in no place or in a part's
 * (`Placed`). A program holds subscriptions; a subscription names sources; a
 * source names nothing.
 */

/** What `update` gives: the next state, and the events it causes. */
export type Next<State, Caused = never> = readonly [State, readonly Caused[]];

/** A class of `T`'s: its constructor, as TypeScript has no `type[T]`. */
export type Class<T> = abstract new (...args: never[]) => T;

/**
 * A class of events a host can give (`refuseUnlessClassOfEvents`). An event of
 * a source is an instance of it, in no place or in places at any depth.
 */
export type Source = Class<unknown>;

/**
 * What a host gives and a pump takes: an instance of a class. The checker
 * refuses a primitive and `null`; not a class given for its instance, nor one
 * that holds what is no value, which the pump asserts (`isValue`).
 */
export type Event = object;

/** A module gives an event: the host gives it to the pump, behind what is queued. */
export type Give = (event: Event) => void;

/**
 * What a function stated to be total raises, handed what it does not support:
 * `spec/README.md`, "The pump". Python's `assert` raises its own; TypeScript
 * has none.
 */
export class AssertionError extends Error {
  override name = "AssertionError";
}

/**
 * `value`, in the place of the part at `place` in its row (`par.ts`). A
 * place's type may name its index exactly (`Placed<0, V>`), so the checker
 * tells places apart; one that names `number` leaves that to the run, which
 * asserts the index is an integer from 0.
 */
export class Placed<Index extends number, Value> {
  readonly place: Index;
  readonly value: Value;

  constructor(place: Index, value: Value) {
    this.place = place;
    this.value = value;
    if (!(Number.isInteger(place) && place >= 0)) {
      throw new AssertionError(
        `${repr(this)} is in no place: a place is a part's index in its row, ` +
          "an integer from 0",
      );
    }
  }

  /**
   * What it places, and `give` in its place: what is given through that is
   * given in this place. What follows a part's output is given so, whether the
   * output is a cause (the host) or a view (`par.ts`).
   *
   * `value` is what it places with no `give`: for a reader that gives nothing,
   * or a parent that drops the place on purpose. An arena that reaches a
   * view's input by `value` and gives it gives it in no place, to every part
   * that holds its class; nothing checks that none does.
   */
  within(give: Give): readonly [Value, Give] {
    return [this.value, (event) => give(new Placed(this.place, event))];
  }
}

/**
 * Assert what the type `Class` cannot say of a class named as a source or as
 * a cause's class: that it is no place class, as places are looked through and
 * no event is of one. A type's arguments are erased and an interface is no
 * value, so the checker refuses what else Python asserts here.
 */
export function refuseUnlessClassOfEvents(form: Source): void {
  if (form === Placed || form.prototype instanceof Placed) {
    throw new AssertionError(
      `${form.name} is no class of events: never \`Placed\`: name what is placed`,
    );
  }
}

/**
 * `value` written out, each function, a class among them, named by `named`;
 * and whether it is a value. A value is a primitive (not `undefined`, and not
 * `NaN`, which is not itself), a function or class within a value, an array of
 * values, or an instance of a class (no plain object, and no built-in, as a
 * `Map`) whose fields are values. A class is written with its fields, in
 * order: `Tick(n=1)`.
 */
function written(
  value: unknown,
  named: (f: Function) => string,
): readonly [string, boolean] {
  switch (typeof value) {
    case "string":
      return [JSON.stringify(value), true];
    case "number":
      return [String(value), !Number.isNaN(value)];
    case "boolean":
      return [String(value), true];
    case "function":
      return [named(value), true];
    case "object": {
      if (value === null) return ["null", true];
      if (Array.isArray(value)) {
        const items = value.map((item: unknown) => written(item, named));
        const text = items.map(([text]) => text).join(", ");
        return [`[${text}]`, items.every(([, isValue]) => isValue)];
      }
      const fields = Object.entries(value).map(
        ([name, field]: [string, unknown]): readonly [string, boolean] => {
          const [text, isValue] = written(field, named);
          return [`${name}=${text}`, isValue];
        },
      );
      const ofClass = value.constructor;
      const isInstance =
        Object.prototype.toString.call(value) === "[object Object]" &&
        typeof ofClass === "function" &&
        ofClass !== Object;
      const name = typeof ofClass === "function" ? named(ofClass) : "Object";
      const text = fields.map(([text]) => text).join(", ");
      return [`${name}(${text})`, isInstance && fields.every(([, isValue]) => isValue)];
    }
    default:
      return [String(value), false];
  }
}

/**
 * Whether `value` is a value. A value is immutable all through, compared by
 * `equal`, and keyed by `key`: so a run counts it once, and a record of it
 * stays true. An event is one, and so are a subscription and what it gives.
 * The checker holds its fields `readonly`; at run time a class's fields are
 * taken as they are. A function or class is a value only within one, compared
 * by identity, as Python compares it.
 */
export function isValue(value: unknown): boolean {
  return typeof value !== "function" && written(value, (f) => f.name)[1];
}

/** `value` as Python's `repr` writes a dataclass: `Placed(place=0, value=Tick(n=1))`. */
export function repr(value: unknown): string {
  return written(value, (f) => f.name)[0];
}

const serials = new WeakMap<Function, number>();
let nextSerial = 0;

/** `f`'s name, and a number no other function's is: two classes may share a name. */
function serialName(f: Function): string {
  let serial = serials.get(f);
  if (serial === undefined) {
    serial = nextSerial++;
    serials.set(f, serial);
  }
  return `${f.name}#${serial}`;
}

/**
 * A string equal to another value's just when the two values are equal: the
 * same class and equal fields, arrays as sequences, primitives by `===`, and a
 * function or class by identity. So `true` is not `1`. The run keys each
 * machine by its subscription's key, as Python's keys it by hashing.
 */
export function key(value: unknown): string {
  return written(value, serialName)[0];
}

/** The one equality of values, the one `key` keys by. */
export function equal(a: unknown, b: unknown): boolean {
  return key(a) === key(b);
}

/**
 * A mealy machine over events, at one of its states. At each event it steps to
 * its next state, and gives its holder messages. Its step is pure and total,
 * as a tea machine's functions are.
 */
export interface Mealy<Message> {
  /** The machine at its next state, and what its holder is given. */
  step(event: unknown): readonly [Mealy<Message>, readonly Message[]];
}

/**
 * What its holder is given, each a `Message`: what its mealy machine gives,
 * from its first state, stepped at every event the pump takes while it is
 * held. It is a value, and so is each message it gives (`isValue`), which its
 * run asserts as it is given.
 */
export interface Subscription<Message> extends Mealy<Message> {
  /**
   * What it asks its host to give it: the pump causes `Hold` of the sources
   * the held subscriptions name. At an event of none of them, its machine
   * gives nothing and keeps its state.
   */
  readonly sources: readonly Source[];

  /**
   * The sources it samples: of the events of each, its machine gives the same
   * if it is given only the latest before each other event. So it cannot tell
   * that a host left the rest out. One of an author's own samples none unless
   * it says so.
   */
  readonly samples?: readonly Source[];
}

/** Each event of the class `source`: the identity over that source. */
export class Each<Message> implements Subscription<Message> {
  readonly source: Class<Message>;

  constructor(source: Class<Message>) {
    refuseUnlessClassOfEvents(source);
    this.source = source;
  }

  get sources(): readonly Source[] {
    return [this.source];
  }

  step(event: unknown): readonly [Each<Message>, readonly Message[]] {
    return [this, event instanceof this.source ? [event] : []];
  }
}

/** The sources `subscriptions` name, each once, in order. */
export function sourcesOf(subscriptions: Iterable<Subscription<unknown>>): readonly Source[] {
  return [...new Set([...subscriptions].flatMap((s) => s.sources))];
}

/**
 * A tea machine: a state, changed only by its messages, which are what it is
 * handed: a program, what its subscriptions give it; a part, what its parent
 * hands it. It begins at its first state, having caused nothing; at each
 * message it may cause events. Its view, for whoever reads it, and its
 * subscriptions, which give it its messages, are functions of its state.
 *
 * Its functions are pure, and total on what each supports. A bound its types
 * cannot carry, a function asserts: handed anything else, it throws
 * `AssertionError`.
 *
 * Machines compose. `MachineParallel` puts a row of them side by side, as one
 * (`par.ts`). A parent that holds a part by hand has three duties. Its own
 * subscriptions contain each of the part's, and it hands the part what they
 * give: nothing checks either. And it shows the part's view in the part's
 * place, or hands the part what follows that view itself: the checker refuses
 * a view that forgets the place, not one that drops it by `value`. A part is
 * given whatever its parent hands it, which may be more than it holds.
 */
export interface Machine<State, Message, View, Caused = never> {
  init(): State;
  update(state: State, message: Message): Next<State, Caused>;
  view(state: State): View;
  /**
   * What it holds at `state`. It is given an event only while it holds a
   * subscription that gives it: the result of what it caused too, which is
   * dropped, silently, if no subscription it holds gives it.
   */
  subscriptions(state: State): readonly Subscription<Message>[];
}
