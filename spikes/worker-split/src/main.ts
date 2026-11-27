// Effect side: starts the worker and serves its commands and subscriptions.
import { once } from "node:events";
import { MessageChannel, Worker } from "node:worker_threads";
import { makeEffects } from "./effects.ts";
import { serve } from "./split.ts";

export type Stats = { pending: number; live: number; dropped: number };

export function start(flavor: "fo" | "elm") {
  const { port1, port2 } = new MessageChannel();
  const worker = new Worker(new URL("./worker.ts", import.meta.url), {
    workerData: { flavor, port: port2 },
    transferList: [port2],
  });
  const effects = makeEffects();
  const views: string[] = [];
  const waiters: Array<[(v: string) => boolean, () => void]> = [];
  const server = serve(port1, effects.handlers, effects.sources, (v) => {
    views.push(v as string);
    for (const w of waiters.splice(0)) if (w[0](v as string)) w[1]();
      else waiters.push(w);
  });
  const ask = async (op: "stats" | "stop"): Promise<Stats> => {
    worker.postMessage(op);
    const [s] = await once(worker, "message");
    return s as Stats;
  };
  const untilView = (pred: (v: string) => boolean) =>
    views.some(pred) ? Promise.resolve() : new Promise<void>((res) => waiters.push([pred, res]));
  const close = async () => {
    server.close();
    port1.close();
    await worker.terminate();
  };
  return { views, effects, server, ask, untilView, close };
}
