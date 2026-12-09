import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { Frame, KeyDown } from "../browser.ts";
import { CLOCK, frames, keyDowns } from "./browsing.ts";
import type { FrameScheduler } from "./browsing.ts";
import { Hold, Time } from "../core/core.ts";
import type { Give } from "../core/core.ts";
import { Read } from "./hosting.ts";

// Node has `EventTarget` but no elements: these stand in for what `isEditable` tests.
class FakeElement extends EventTarget {
  isContentEditable = false;
}
class FakeInput extends FakeElement {}
Object.assign(globalThis, {
  HTMLElement: FakeElement,
  HTMLInputElement: FakeInput,
  HTMLTextAreaElement: class extends FakeElement {},
  HTMLSelectElement: class extends FakeElement {},
});

/** A key-down of `key` at `target`, as the browser dispatches it; whether its default was prevented. */
function press(target: EventTarget, key: string, held: Partial<Chord> = {}): boolean {
  const { altGraph, ...chord }: Chord = {
    ctrlKey: false, metaKey: false, altKey: false, shiftKey: false, altGraph: false, ...held,
  };
  const getModifierState = (modifier: string) => modifier === "AltGraph" && altGraph;
  const event = Object.assign(new Event("keydown", { cancelable: true }), { key, getModifierState }, chord);
  target.dispatchEvent(event);
  return event.defaultPrevented;
}

/** The keys a key-down may be pressed with; AltGr is read by `getModifierState`. */
type Chord = Pick<KeyboardEvent, "ctrlKey" | "metaKey" | "altKey" | "shiftKey"> & { altGraph: boolean };

/** A scheduler whose frames run when the test says. */
class FakeScheduler implements FrameScheduler {
  readonly pending = new Map<number, FrameRequestCallback>();
  next = 0;

  requestAnimationFrame(callback: FrameRequestCallback): number {
    this.pending.set(++this.next, callback);
    return this.next;
  }

  cancelAnimationFrame(handle: number): void {
    this.pending.delete(handle);
  }

  /** Run each frame pending now. */
  runFrames(): void {
    const now = [...this.pending.values()];
    this.pending.clear();
    for (const callback of now) callback(0);
  }
}

describe("keyDowns", () => {
  const given: unknown[] = [];
  const give: Give = (event) => void given.push(event);

  it("gives each key-down while held, and none once dropped", () => {
    given.length = 0;
    const window = new EventTarget();
    const source = keyDowns(window, () => false);
    press(window, "x");
    source.perform(new Hold([KeyDown]), give);
    press(window, "x");
    source.perform(new Hold([]), give);
    press(window, "y");
    assert.deepEqual(given, [new KeyDown("x")]);
  });

  it("prevents the default exactly of a key with a command", () => {
    given.length = 0;
    const window = new EventTarget();
    keyDowns(window, (key) => key === "r").perform(new Hold([KeyDown]), give);
    assert.deepEqual([press(window, "r"), press(window, "x")], [true, false]);
    assert.deepEqual(given, [new KeyDown("r"), new KeyDown("x")]);
  });

  it("gives nothing of a chord, and keeps the browser's default", () => {
    given.length = 0;
    const window = new EventTarget();
    keyDowns(window, (key) => key === "r" || key === "?").perform(new Hold([KeyDown]), give);
    const chords = [{ ctrlKey: true }, { metaKey: true }, { altKey: true }];
    assert.deepEqual(chords.map((held) => press(window, "r", held)), [false, false, false]);
    assert.equal(press(window, "?", { shiftKey: true }), true);
    assert.deepEqual(given, [new KeyDown("?")]);
  });

  it("takes a key typed with AltGr for its key, though Windows reports it as Ctrl+Alt", () => {
    given.length = 0;
    const window = new EventTarget();
    keyDowns(window, (key) => key === "@").perform(new Hold([KeyDown]), give);
    assert.equal(press(window, "@", { ctrlKey: true, altKey: true, altGraph: true }), true);
    assert.deepEqual(given, [new KeyDown("@")]);
  });

  it("gives nothing of a key typed into an editable element", () => {
    given.length = 0;
    const input = new FakeInput();
    keyDowns(input, () => true).perform(new Hold([KeyDown]), give);
    assert.equal(press(input, "r"), false);
    assert.deepEqual(given, []);
  });
});

describe("frames", () => {
  it("requests a frame at a time only while held, and gives each", () => {
    const given: unknown[] = [];
    const scheduler = new FakeScheduler();
    const source = frames(scheduler);
    const give: Give = (event) => void given.push(event);

    source.perform(new Hold([KeyDown]), give);
    assert.equal(scheduler.pending.size, 0);
    source.perform(new Hold([Frame]), give);
    source.perform(new Hold([Frame, KeyDown]), give);
    assert.equal(scheduler.pending.size, 1);
    scheduler.runFrames();
    assert.equal(scheduler.pending.size, 1);
    source.perform(new Hold([]), give);
    assert.equal(scheduler.pending.size, 0);
    assert.deepEqual(given, [new Frame()]);
  });
});

describe("CLOCK", () => {
  it("reads the time in whole ms", () => {
    const [reading] = CLOCK.ask(new Read());
    assert.ok(reading instanceof Time && Number.isInteger(reading.now), String(reading));
  });
});
