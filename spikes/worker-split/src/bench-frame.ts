// Round trip from a frame reply on the effect side to the view it causes arriving back
// there. Node has no requestAnimationFrame; a 16 ms interval stands in for it.
import { MessageChannel, Worker } from "node:worker_threads";
import { run } from "./core-fo.ts";
import { program } from "./program-frame.ts";
import { serve } from "./split.ts";
import type { Source } from "./types.ts";

const FRAMES = 120;
type View = { frames: number; time: number };

function measure(wire: (frame: Source<unknown, { time: number }>, onView: (v: View) => void) => () => void) {
  return new Promise<number[]>((resolve) => {
    const rtts: number[] = [];
    const frame: Source<unknown, { time: number }> = (_s, reply) => {
      const id = setInterval(() => reply({ time: performance.now() }), 16);
      return () => clearInterval(id);
    };
    const done = wire(frame, (v) => {
      if (v.frames === 0) return;
      rtts.push(performance.now() - v.time);
      if (rtts.length === FRAMES) (done(), resolve(rtts));
    });
  });
}

const inProcess = () =>
  measure((frame, onView) => run(program, {}, { frame }, { render: onView }).stop);

const split = () =>
  measure((frame, onView) => {
    const { port1, port2 } = new MessageChannel();
    const w = new Worker(new URL("./worker-frame.ts", import.meta.url), {
      workerData: { port: port2 },
      transferList: [port2],
    });
    const server = serve(port1, {}, { frame }, (v) => onView(v as View));
    return () => (server.close(), port1.close(), void w.terminate());
  });

const summary = (xs: number[]) => {
  const s = [...xs].sort((a, b) => a - b);
  const q = (p: number) => s[Math.min(s.length - 1, Math.floor(p * s.length))]!.toFixed(3);
  return `n=${s.length} p50=${q(0.5)}ms p95=${q(0.95)}ms max=${q(1)}ms`;
};

console.log("in-process", summary(await inProcess()));
console.log("worker    ", summary(await split()));
