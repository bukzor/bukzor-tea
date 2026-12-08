/**
 * A host, generic: a pump, the world's events, and two performers, of modules:
 * the program's, and the world's. And what it causes before every event, a read
 * of the dense sources.
 *
 * Every host gives `Started` first (`tea/core/started.ts`); each arena's host
 * gives its own events beside it (`tea/browser.ts`).
 */

import { AssertionError, Placed, Started, refuseUnlessClassOfEvents, repr } from "./core.ts";
import type {
  Anywhere,
  Class,
  Event,
  Give,
  Hold,
  Machine,
  Output,
  Run,
  Show,
  Source,
  Subscription,
} from "./core.ts";
import { Pump } from "./pump.ts";

/**
 * A module performs what is of its class, in any place, and nothing else: and
 * says whether it did.
 */
type Performing = (caused: unknown, give: Give) => boolean;

/**
 * A sync module returns what follows of what is of its class, and nothing of
 * anything else.
 */
type Asking = (caused: unknown) => readonly Event[];

/**
 * That each dense source be read: each sync module of it returns the present
 * reading of its sources, each an event of its source. The event they are read
 * for waits on them. A host with no dense source has none.
 *
 * It is asked, not performed: a plain module of it is never handed one.
 */
export class Read {
  /**
   * The checker compares classes by shape, and a class with no fields admits
   * any value: so a performer of `Read` would pass as one of every cause. This
   * makes it compare by name. It is never assigned, and no value holds it.
   */
  declare private readonly read: never;
}

/** Whether `kind` is `of`, or a class below it. */
function isSubclass(kind: Function, of: Source): boolean {
  return kind === of || kind.prototype instanceof of;
}

/**
 * Host modules, each of a class of cause, in order: of each cause of the class
 * `Cause`, a performer. Each module performs what is of its class, and gives
 * what follows as events, whenever it follows, through the `give` it was
 * handed with that cause. Performing commutes with placing: a cause in a
 * part's place (`tea/core/par.ts`) is performed as the cause it places, and
 * what a module gives through its `give` is given in the same place. A module
 * that gives through a `give` handed with another cause gives in that cause's
 * place; nothing checks that none does.
 *
 * `p.plus(q)` is the modules of both, in order: a performer of what either
 * performs. `NOBODY` is no module, a performer of nothing. Python's
 * `Performer` is this class and `Performer` both: there a sum is made by
 * `__new__`, past the constructor, which TypeScript has no way to do.
 */
export class Performers<Cause> {
  readonly modules: readonly Performing[];
  readonly syncModules: readonly Asking[];

  constructor(modules: readonly Performing[], syncModules: readonly Asking[]) {
    this.modules = modules;
    this.syncModules = syncModules;
  }

  /** Python's `self + other`: TypeScript has no operators of its own. */
  plus<Other>(other: Performers<Other>): Performers<Cause | Other> {
    return new Performers(
      [...this.modules, ...other.modules],
      [...this.syncModules, ...other.syncModules],
    );
  }

  /**
   * Perform `caused` by each module of a class it is of, in order. There is
   * one, or it is an error that names `caused`, whatever the checker passed: a
   * `Class<Cause>` admits a class below `Cause`, whose module performs only
   * some of it.
   */
  perform(caused: Anywhere<Cause>, give: Give): void {
    const performed = this.modules.map((performing) => performing(caused, give));
    if (!performed.includes(true)) {
      throw new AssertionError(
        `no module performs ${repr(caused)}: add one of its class, ` +
          `\`.plus(new Performer(${unplaced(caused)}, perform))\``,
      );
    }
  }

  /** What each sync module of a class `caused` is of returns, in order. */
  ask(caused: unknown): readonly Event[] {
    return this.syncModules.flatMap((asking) => asking(caused));
  }
}

/** The module that performs each of `cause`, in any place, by `perform`. */
function module<Cause>(
  cause: Class<Cause>,
  perform: (caused: Cause, give: Give) => void,
): Performing {
  refuseUnlessClassOfEvents(cause);
  const performing = (caused: unknown, give: Give): boolean => {
    if (caused instanceof Placed) {
      return performing(...caused.within(give));
    } else if (caused instanceof cause) {
      perform(caused, give);
      return true;
    } else {
      return false;
    }
  };
  return performing;
}

/** The name of the class of what `caused` places, at any depth. */
function unplaced(caused: unknown): string {
  if (caused instanceof Placed) return unplaced(caused.value);
  return typeof caused === "object" && caused !== null ? caused.constructor.name : typeof caused;
}

/**
 * One module, of the class `cause`, which is not `Read`: that is asked, of a
 * `SyncPerformer`, never performed. Its type is taken from `cause` and
 * `perform`.
 */
export class Performer<Cause> extends Performers<Cause> {
  constructor(cause: Class<Cause>, perform: (caused: Cause, give: Give) => void) {
    if (isSubclass(cause, Read)) {
      throw new AssertionError(
        `a plain performer of ${cause.name} is never handed \`Read()\`, which is ` +
          "asked: a dense source is `new SyncPerformer(Read, read)`, which returns " +
          "its readings",
      );
    }
    super([module(cause, perform)], []);
  }
}

/**
 * One module whose events follow at once: performing a cause, it returns
 * them, so it has given them before it returns. Its type is taken from its
 * arguments, as a `Performer`'s.
 */
export class SyncPerformer<Cause> extends Performers<Cause> {
  constructor(cause: Class<Cause>, gives: (caused: Cause) => readonly Event[]) {
    const performing = module(cause, (caused: Cause, give: Give) => {
      for (const event of gives(caused)) give(event);
    });
    const asking = (caused: unknown): readonly Event[] =>
      caused instanceof cause ? gives(caused) : [];
    super([performing], [asking]);
  }
}

/** No module: a performer of nothing. */
export const NOBODY = new Performers<never>([], []);

/**
 * What performs each `Cause`: what a host is handed as the program's
 * performer. A `Performers` is one, of its causes in any place.
 *
 * Asked of it: performing commutes with placing, as a `Performers`' does of
 * modules that each give through the `give` handed with their cause. Nothing
 * checks that it does.
 */
export interface Performs<Cause> {
  perform(caused: Cause, give: Give): void;
}

/**
 * What performs each `Cause`, and asked of `Read`, returns the readings: what
 * a host is handed as the world's performer. A `Performers` is one. Its
 * readings are in no place, as its host asserts: a reading in a place is never
 * thinned, so a host could not leave it out.
 */
export interface PerformsAndReads<Cause> extends Performs<Cause> {
  ask(read: Read): readonly Event[];
}

/**
 * A pump of a program's run, `running` (`new Running(program)`, or a monitor
 * of it), and two performers: the program's, `performer`, of what the program
 * causes; and the world's, `world`, of what the pump causes, `Hold` and
 * `Show`. Each is handed only its own, so the world's never takes a program's
 * cause for the pump's. It asks the world's sync modules of `Read` before
 * every event, and leaves out every other event of a source it reads: so it
 * refuses a subscription that could tell, as it is held. It knows no program.
 *
 * The checker refuses a host whose program's performer does not perform each
 * class its program causes, or whose world's does not perform `Hold` and
 * `Show`. So it refuses a program that causes `Hold` or `Show` but has no
 * module of its own of it. Whatever it passes, a cause no module of
 * `Performers` performs is an error that names it, as it is caused. A module
 * of both a cause and `Hold` is handed to both: of the cause, to the
 * program's; of `Hold`, to the world's.
 *
 * Made, it gives the pump `Started` and has it drain: the world's modules are
 * handed the first `Hold` and `Show`, and what the program causes at the start
 * is performed, before it returns. Then it gives the pump whatever the world
 * and its modules give, all of it: the pump judges each at its turn.
 */
export class Host<State, Message, View, Caused> {
  readonly performer: Performs<Caused>;
  readonly world: PerformsAndReads<Hold | Show<View>>;
  /** Each class of reading it has read: a source every other event of which it leaves out. */
  readonly dense = new Set<Function>();
  readonly pump: Pump<State, Message, View, Caused>;

  /** Its types are taken from `running`: the performers are checked against them. */
  constructor(
    running: Machine<Run<State, Message, View, Caused>, unknown, View, Output<Message, View, Caused>>,
    performer: Performs<NoInfer<Caused>>,
    world: PerformsAndReads<Hold | Show<NoInfer<View>>>,
  ) {
    this.performer = performer;
    this.world = world;
    this.pump = new Pump(
      running,
      (caused) => this.perform(caused),
      (change) => this.change(change),
      (subscriptions) => this.refuseUnserved(subscriptions),
    );
    this.give(new Started());
  }

  /**
   * Perform what the program caused by each of the program's modules of a
   * class it is of, in order. Each gives what follows to the host.
   */
  perform(caused: Caused): void {
    this.performer.perform(caused, (event) => this.give(event));
  }

  /**
   * Refuse each of `subscriptions` that names a dense source, one whose
   * readings the host has read, and does not sample it: it could tell that the
   * host leaves out every event of the source but those it reads, and what it
   * gave would turn on events nobody holds. A host with no dense source
   * refuses nothing.
   */
  refuseUnserved(subscriptions: readonly Subscription<unknown>[]): void {
    for (const subscription of subscriptions) {
      for (const dense of this.dense) {
        const names = subscription.sources.some((s) => isSubclass(dense, s));
        const samples = (subscription.samples ?? []).some((s) => isSubclass(dense, s));
        if (names && !samples) {
          throw new AssertionError(
            `${repr(subscription)} is refused: it would be given every event ` +
              `of \`${dense.name}\`, a dense source, which this host reads only ` +
              "just before each other event; sample it, " +
              `\`new Sampled(${dense.name}, at)\``,
          );
        }
      }
    }
  }

  /**
   * Perform what the pump caused by each of the world's modules of a class it
   * is of, in order. Each gives what follows to the host.
   */
  change(change: Hold | Show<View>): void {
    this.world.perform(change, (event) => this.give(event));
  }

  /**
   * Give the pump `events`, in order, each just after the readings the world's
   * sync modules of `Read` return, and have it drain: all of them, or none, if
   * a reader throws or the pump refuses one. Once the pump has failed, it does
   * nothing but throw `Failed`: it reads nothing. Every event but a reading
   * passes here: the world's, each module's, whenever it gives, and `Started`.
   * From one thread only, as a browser's events are: the pump's guard against
   * a drain within a drain is not a lock.
   */
  give(...events: readonly Event[]): void {
    this.pump.refuseIfFailed();
    const withReadings = events.flatMap((event) => [...this.read(), event]);
    this.pump.append(...withReadings);
    this.pump.drain();
  }

  /**
   * Ask the world's sync modules of `Read`: what they return, each a reading
   * in no place, of a source that is then dense.
   */
  read(): readonly Event[] {
    const readings = this.world.ask(new Read());
    if (readings.some((r) => r instanceof Placed)) {
      throw new AssertionError(
        `a reading in a place, among ${repr(readings)}: a reader returns what ` +
          "it reads in no place, as a reading in a place is never thinned, so " +
          "its host could not leave it out",
      );
    }
    for (const reading of readings) this.dense.add(reading.constructor);
    return readings;
  }
}
