import { workerData, type MessagePort } from "node:worker_threads";
import { run } from "./core-fo.ts";
import { program } from "./program-frame.ts";
import { proxies } from "./split.ts";

const p = proxies((workerData as { port: MessagePort }).port, [], ["frame"]);
p.attach(run(program, p.handlers, p.sources, { render: p.render }).dispatch as (m: unknown) => void);
