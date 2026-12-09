import assert from "node:assert/strict";
import { describe, it } from "node:test";

import * as canvas from "./canvas.ts";
import { Frame, KeyDown } from "./tea/browser.ts";
import * as hosting from "./tea/hosting.ts";
import * as tea from "./tea/tea.ts";
import * as testing from "./tea/testing.ts";

/** Each event at its instant, each behind the time read at it, as a host gives them. */
const RESUME_AND_UNBOUND_WHILE_RUNNING_THEN_HELP: readonly (readonly [number, object])[] = [
  [5000, new KeyDown("r")],
  [5016, new Frame()],
  [5020, new KeyDown("r")], // resume, while running: unchanged
  [5032, new Frame()],
  [5040, new KeyDown("x")], // bound to nothing: unchanged
  [5044, new Frame()],
  [5048, new KeyDown("?")], // help, open
  [5056, new KeyDown("?")], // help, closed
];

const HELP = ["Space  pause or run", "r  run", ".  one frame on, paused", "?  this help"];

describe("the canvas", () => {
  it("ignores resume while running and a key bound to nothing, and shows help", () => {
    const running = new hosting.Running(canvas.CANVAS);
    let run = running.init();
    const shown: canvas.View[] = [running.view(run)]; // each view drawn, as it changes
    const events = [new tea.Time(0), new tea.Started()];
    for (const [now, event] of RESUME_AND_UNBOUND_WHILE_RUNNING_THEN_HELP) {
      events.push(new tea.Time(now), event);
    }
    for (const event of events) {
      const [next, outputs] = running.update(run, event);
      run = next;
      for (const { view } of outputs) if (!testing.equal(view, shown.at(-1))) shown.push(view);
    }

    assert.deepEqual(
      shown.map((view) => [view.shader.time, view.help]),
      [
        ...[[0, null], [16, null], [32, null], [44, null]],
        ...[[44, HELP], [44, null]],
      ],
    );
  });
});
