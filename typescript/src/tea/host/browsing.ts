/**
 * The browser's world, of any program: the modules a browser host is handed as
 * the world's performer. Each source is a module of `Hold`, which runs it while
 * it is held: key-downs and frames. The clock is a dense source, a sync module
 * of `Read`. Drawing is a module of `Show`. A page adds them, `.plus`, and
 * hands the sum to its `Host`.
 *
 * Named apart from `tea/browser.ts`, whose events it gives, so that it does not
 * read as the host's edge to that module (`python/README.md`). It is the only
 * module of the host that imports it.
 */

import { Frame, KeyDown } from "../browser.ts";
import type { Key } from "../browser.ts";
import { Hold, Show, Time } from "../core/core.ts";
import type { Give } from "../core/core.ts";
import { Performer, Read, SyncPerformer } from "./hosting.ts";
import type { Performers } from "./hosting.ts";

/** Whether `hold` holds a source `kind`'s events are of: `kind`, or a class above it. */
function holds(hold: Hold, kind: Function): boolean {
  return hold.sources.some((source) => kind === source || kind.prototype instanceof source);
}

/** Whether `t` takes typing: then a key typed into it is not the page's. The owner's, `lib/keybindings.ts`. */
function isEditable(t: unknown): boolean {
  return (
    t instanceof HTMLInputElement ||
    t instanceof HTMLTextAreaElement ||
    t instanceof HTMLSelectElement ||
    (t instanceof HTMLElement && t.isContentEditable)
  );
}

/**
 * Whether a key-down is pressed with Ctrl, Meta or Alt: then it is the browser's
 * or the system's (Ctrl+R reloads), not the page's. Shift is part of the key:
 * `?` is Shift+/, and so is AltGr: `@` is AltGr+Q on a German keyboard, which
 * Windows reports as Ctrl+Alt.
 */
function isChord(event: KeyboardEvent): boolean {
  if (event.getModifierState("AltGraph")) return false;
  return event.ctrlKey || event.metaKey || event.altKey;
}

/** Where key-downs arrive: `window`, on a page. */
export type KeyTarget = Pick<Window, "addEventListener" | "removeEventListener">;

/**
 * The source of `KeyDown`: while it is held, each key-down at `target` not in an
 * editable element and not a chord is given, and its default prevented if
 * `hasCommand(key)`.
 * The browser decides that inside the event, before the program has run, so
 * the page hands in which keys have a command: the program's bindings, read as
 * data.
 */
export function keyDowns(target: KeyTarget, hasCommand: (key: Key) => boolean): Performers<Hold> {
  let listening: ((event: KeyboardEvent) => void) | null = null;
  return new Performer(Hold, (hold: Hold, give: Give) => {
    if (holds(hold, KeyDown) && listening === null) {
      listening = (event) => {
        if (isEditable(event.target) || isChord(event)) return;
        if (hasCommand(event.key)) event.preventDefault();
        give(new KeyDown(event.key));
      };
      target.addEventListener("keydown", listening);
    } else if (!holds(hold, KeyDown) && listening !== null) {
      target.removeEventListener("keydown", listening);
      listening = null;
    }
  });
}

/** What requests animation frames: `window`, on a page. */
export type FrameScheduler = Pick<Window, "requestAnimationFrame" | "cancelAnimationFrame">;

/**
 * The source of `Frame`: while it is held, one frame is requested at a time,
 * and each is given. Dropped, the pending request is cancelled. If giving a
 * frame throws, as a failed host's give does, no frame is requested after it.
 */
export function frames(scheduler: FrameScheduler): Performers<Hold> {
  let held = false;
  let pending: number | null = null;
  return new Performer(Hold, (hold: Hold, give: Give) => {
    const frame = (): void => {
      pending = null;
      give(new Frame());
      if (held && pending === null) pending = scheduler.requestAnimationFrame(frame);
    };
    held = holds(hold, Frame);
    if (held && pending === null) {
      pending = scheduler.requestAnimationFrame(frame);
    } else if (!held && pending !== null) {
      scheduler.cancelAnimationFrame(pending);
      pending = null;
    }
  });
}

/** The clock, a dense source: its reading, `Time`, in whole ms. */
export const CLOCK = new SyncPerformer(Read, () => [new Time(Math.floor(performance.now()))]);

/** Drawing: each view shown is handed to `draw`, with the `give` for what its inputs name. */
export function drawing<View>(draw: (view: View, give: Give) => void): Performers<Show<View>> {
  return new Performer(Show<View>, (show: Show<View>, give: Give) => draw(show.view, give));
}
