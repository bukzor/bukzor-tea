// The reconciler for the canvas's `subscriptions`: a requestAnimationFrame loop
// that runs exactly while the program subscribes to "frames".
import type { Subscriptions } from "../src/canvas.ts";
import type { Reconciler } from "../src/pump.ts";

/** Starts the loop when "frames" appears, cancels it when "frames" goes; each frame calls `onFrame`. */
export function animationFrames(onFrame: () => void): Reconciler<Subscriptions> {
  let id: number | undefined; // the pending request, while the loop runs
  const frame = () => {
    id = requestAnimationFrame(frame);
    onFrame();
  };
  return (next) => {
    const wanted = next?.includes("frames") ?? false;
    if (wanted && id === undefined) id = requestAnimationFrame(frame);
    if (!wanted && id !== undefined) {
      cancelAnimationFrame(id);
      id = undefined;
    }
  };
}
