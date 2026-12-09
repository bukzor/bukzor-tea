/**
 * What a test of a host is written with: a test's world, the arena its host
 * runs in; and a program, or its run, played on the host through a script, and
 * what the program is given there.
 */

import { Hold, Running, Show, Time } from "../core/core.ts";
import type { Event, Give, Instant, Machine, Output, Run, Source } from "../core/core.ts";
import type { Double } from "../core/fixtures.ts";
import { DOUBLER } from "./fixtures.ts";
import { Host, Performer, Read, SyncPerformer } from "./hosting.ts";
import type { Performers, Performs } from "./hosting.ts";
import { Monitor, Updated, monitoring } from "../record/record.ts";

/**
 * A test's world, the arena its host runs in: its clock, which reads `now`,
 * its one dense source; and what its host handed it, each set of sources held
 * and each view shown.
 */
export class World<View> {
  now: Instant;
  readonly held: (readonly Source[])[] = [];
  readonly shown: View[] = [];

  constructor(now: Instant = 0) {
    this.now = now;
  }

  readonly hold = (hold: Hold, _give: Give): void => {
    this.held.push(hold.sources);
  };

  readonly show = (show: Show<View>, _give: Give): void => {
    this.shown.push(show.view);
  };

  readonly read = (_read: Read): readonly [Time] => [new Time(this.now)];

  /** The modules its host is handed: of `Hold` and `Show`, and a sync module of `Read`. */
  get performer(): Performers<Hold | Show<View> | Read> {
    return new Performer(Hold, this.hold)
      .plus(new Performer(Show<View>, this.show))
      .plus(new SyncPerformer(Read, this.read));
  }
}

/** Moments: the world's time, in ms, and the events that happen then, together. */
export type Script = readonly (readonly [number, readonly Event[]])[];

/**
 * The world of a host with `performer` and the world's, having run `program`
 * through `script`. The program may cause what `performer` performs, in any
 * place: `NOBODY`, if it causes nothing.
 */
export function run<State, Message, View, Caused>(
  program: Machine<State, Message, View, Caused>,
  script: Script,
  performer: Performs<NoInfer<Caused>>,
): World<View> {
  return play(new Running(program), script, performer);
}

/**
 * As `run`, of a program's run as a tea machine: `new Running(program)`, or a
 * monitor of it.
 */
export function play<State, Message, View, Caused>(
  running: Machine<Run<State, Message, View, Caused>, unknown, View, Output<Message, View, Caused>>,
  script: Script,
  performer: Performs<NoInfer<Caused>>,
): World<View> {
  const world = new World<View>();
  const host = new Host(running, performer, world.performer);
  for (const [at, events] of script) {
    world.now = at;
    host.give(...events);
  }
  return world;
}

/**
 * Each message `program` is given, in order, while it runs through `script`
 * on a host with the doubler.
 */
export function given<State, Message, View>(
  program: Machine<State, Message, View, Double>,
  script: Script,
): unknown[] {
  const records: unknown[] = [];
  monitoring(
    ["given"],
    (record) => {
      if (record instanceof Updated) records.push(record.message);
    },
    () => run(new Monitor("given", program), script, DOUBLER),
  );
  return records;
}
