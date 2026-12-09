// The canvas in a browser: a host of its run, with the browser's world, which
// draws each view the canvas shows. The canvas causes nothing.
import { BINDINGS, CANVAS, keymap } from "../src/canvas.ts";
import type { View } from "../src/canvas.ts";
import * as hosting from "../src/tea/hosting.ts";
import * as testing from "../src/tea/testing.ts";
import { shader } from "./draw.ts";

const help = document.getElementById("help")!;
const status = document.getElementById("status")!;
const draw = await shader(document.querySelector("canvas")!);
let drawn = 0; // shown on the page, where the headless check reads it

function show(view: View): void {
  draw(view.shader.time / 1000);
  help.hidden = view.help === null;
  help.textContent = view.help?.join("\n") ?? "";
  drawn += 1;
  status.textContent = `frame ${drawn}, time ${view.shader.time} ms`;
}

new hosting.Host(
  new testing.Running(CANVAS),
  hosting.NOBODY,
  hosting.browsing
    .keyDowns(window, (key) => keymap(BINDINGS, key) !== null)
    .plus(hosting.browsing.frames(window))
    .plus(hosting.browsing.CLOCK)
    .plus(hosting.browsing.drawing(show)),
);
