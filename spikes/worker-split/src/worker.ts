// Update side: the core runs here with proxy interpreters.
import { parentPort, workerData, type MessagePort } from "node:worker_threads";
import * as elm from "./core-elm.ts";
import * as fo from "./core-fo.ts";
import { cmdTypes, subTypes } from "./effects.ts";
import { program as elmProgram } from "./program-elm.ts";
import { program as foProgram } from "./program-fo.ts";
import { proxies } from "./split.ts";

const { flavor, port } = workerData as { flavor: "fo" | "elm"; port: MessagePort };
const p = proxies(port, cmdTypes, subTypes);
const handle =
  flavor === "fo"
    ? fo.run(foProgram, p.handlers, p.sources, { render: p.render })
    : elm.run(elmProgram, p.handlers, p.sources, { render: p.render });
p.attach(handle.dispatch as (msg: unknown) => void);

parentPort!.on("message", (op: "stats" | "stop") => {
  if (op === "stop") handle.stop();
  parentPort!.postMessage(p.stats());
});
