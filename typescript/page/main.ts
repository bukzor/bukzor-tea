// The composition root: the canvas program, run by the pump with a page's parts.
import { canvas } from "../src/canvas.ts";
import { pump } from "../src/pump.ts";
import { shader } from "./draw.ts";
import { animationFrames } from "./frames.ts";
import { helpLines, keyHandler } from "./keys.ts";

const help = document.getElementById("help")!;
const status = document.getElementById("status")!;
help.textContent = helpLines().join("\n");
const draw = await shader(document.querySelector("canvas")!);
let frames = 0; // frames drawn; the headless check reads it from `data-frames`

const app = pump(canvas, {
  // The clock, rounded before it enters the program.
  level: () => ({ now: Math.floor(performance.now()) }),
  // Runs requestAnimationFrame while the program subscribes; each frame asks for a new view.
  subscriptions: animationFrames(() => app.refresh()),
  // Called only when the view differs from the one drawn.
  view: (view) => {
    if (view === undefined) return; // withdrawn after a failure: leave the last frame up
    draw(view.time / 1000);
    help.hidden = !view.help;
    frames += 1;
    status.textContent = `frame ${frames}, time ${view.time} ms`;
    document.body.dataset.frames = String(frames);
  },
});

window.addEventListener("keydown", keyHandler(app.dispatch));
