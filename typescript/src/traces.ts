/**
 * The traces under `spec/*\/traces/`, which the Python writes: each the records
 * of a monitor of a program's run, `Monitor(name, Running(program))`. Here,
 * each is replayed against this binding's run of its program.
 */

import * as ask from "./ask.ts";
import * as book from "./book.ts";
import * as canvas from "./canvas.ts";
import * as counter from "./counter.ts";
import * as browser from "./tea/browser.ts";
import { Running, loop, par } from "./tea/core/core.ts";
import * as fixtures from "./tea/core/fixtures.ts";
import type { Machine } from "./tea/core/core.ts";
import { Monitor, replay, vocabulary } from "./tea/record/record.ts";
import type { Divergence, Record, Vocabulary } from "./tea/record/record.ts";
import * as tea from "./tea/tea.ts";
import * as web from "./web.ts";

/** The spec's directory, which holds the traces. */
export const SPEC = new URL("../../spec/", import.meta.url);

/**
 * The trace at `path` under `spec/`: the records of `program`'s run, monitored
 * as `name`, whose values are built of `known` classes.
 */
export class Trace {
  readonly path: string;
  readonly name: string;
  readonly program: Machine<unknown, unknown, unknown, unknown>;
  readonly known: Vocabulary;

  constructor(
    path: string,
    name: string,
    program: Machine<unknown, unknown, unknown, unknown>,
    known: Vocabulary,
  ) {
    this.path = path;
    this.name = name;
    this.program = program;
    this.known = known;
  }

  /** Each of `records` that this trace's monitored run does not reproduce. */
  divergences(records: Iterable<Record>): Iterable<Divergence> {
    return replay(new Monitor(this.name, new Running(this.program)), records);
  }
}

/** What a trace of the asker may hold: the classes of these modules. */
export const ASKER_KNOWN = vocabulary(ask, tea, par, loop);

/** What a trace of the canvas may hold. */
export const CANVAS_KNOWN = vocabulary(canvas, browser, tea, par, loop);

/** What a trace of the counter beside the book may hold. */
export const COUNTER_AND_BOOK_KNOWN = vocabulary(counter, book, web, tea, par, loop);

/**
 * What a trace of `fixtures.HeldAgain` or `fixtures.HeldAgainWithinAnEvent`
 * may hold.
 */
export const HELD_AGAIN_KNOWN = vocabulary(fixtures, tea, loop);

export const TRACES: readonly Trace[] = [
  new Trace("ask/traces/asked-twice.jsonl", "asker", new ask.Asker(), ASKER_KNOWN),
  new Trace(
    "ask/traces/two-side-by-side.jsonl",
    "askers",
    new tea.MachinePair(new ask.Asker(), new ask.Asker()),
    ASKER_KNOWN,
  ),
  new Trace("canvas/traces/run-pause-step.jsonl", "canvas", canvas.CANVAS, CANVAS_KNOWN),
  new Trace("canvas/traces/key-and-frame-together.jsonl", "canvas", canvas.CANVAS, CANVAS_KNOWN),
  new Trace(
    "counter-and-book/traces/clicked-up-up-down.jsonl",
    "counter-and-book",
    new tea.MachinePair(new counter.Counter(), new book.Book()),
    COUNTER_AND_BOOK_KNOWN,
  ),
  new Trace(
    "held-again/traces/a-tick-then-held-again.jsonl",
    "held-again",
    new fixtures.HeldAgain(),
    HELD_AGAIN_KNOWN,
  ),
  new Trace(
    "held-again/traces/held-again-within-an-event.jsonl",
    "held-again-within-an-event",
    new fixtures.HeldAgainWithinAnEvent(),
    HELD_AGAIN_KNOWN,
  ),
];
