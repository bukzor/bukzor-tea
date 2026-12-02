// The replay harness: spec/README.md, "Replaying a trace". It calls the same
// `step` the pump calls, and supplies nothing the trace does not.
//
//     node src/replay.ts ../spec/*/traces/*.jsonl
//
// A trace's program is named by its directory: <program>/traces/<name>.jsonl.
import { readdirSync, readFileSync } from "node:fs";
import { basename, dirname, join, relative } from "node:path";
import { fileURLToPath } from "node:url";

import { ask } from "./ask.ts";
import { canvas } from "./canvas.ts";
import { type Data, equal } from "./data.ts";
import { type Arrival, start, step } from "./loop.ts";
import type { Msg, Program } from "./program.ts";

/** One line of a trace: spec/trace.schema.json. */
type Line = {
  readonly edge_in: Arrival;
  readonly level_in: Data;
  readonly edge_out: Data;
  readonly level_out: { readonly subscriptions: Data; readonly view: Data };
};

/** The first pair that is not equal: its line, from 1, which of the three, and both values. */
export type Divergence = {
  readonly line: number;
  readonly part: "edge_out" | "subscriptions" | "view";
  readonly trace: Data;
  readonly step: Data;
};

/** Replays a trace's text against `program`; `null` when every line is equal. */
export function replay<State, M extends Msg, L extends Data, Subs extends Data, View extends Data>(
  program: Program<State, M, L, Subs, View>,
  text: string,
): Divergence | null {
  let loop = start(program);
  const lines = text.split("\n");
  if (lines.at(-1) === "") lines.pop(); // the newline that ends the last line
  for (const [i, json] of lines.entries()) {
    const r = JSON.parse(json) as Line;
    // A trace of a program holds only the messages and level-inputs it accepts.
    const [next, out] = step(program, loop, r.edge_in as Arrival<M>, r.level_in as L);
    loop = next;
    const pairs = [
      ["edge_out", r.edge_out, out.edgeOut],
      ["subscriptions", r.level_out.subscriptions, out.subscriptions],
      ["view", r.level_out.view, out.view],
    ] as const;
    for (const [part, trace, got] of pairs) {
      if (!equal(got, trace)) return { line: i + 1, part, trace, step: got };
    }
  }
  return null;
}

/** Each program with a trace, by its directory's name under spec/. */
export const programs: Readonly<Record<string, (text: string) => Divergence | null>> = {
  canvas: (text) => replay(canvas, text),
  ask: (text) => replay(ask, text),
};

export function replayFile(path: string): Divergence | null {
  const program = basename(dirname(dirname(path)));
  const run = programs[program];
  if (run === undefined) throw new Error(`${path}: no program named ${program}`);
  return run(readFileSync(path, "utf8"));
}

/** Every file at spec/<program>/traces/*.jsonl. */
export function traceFiles(spec = fileURLToPath(new URL("../../spec/", import.meta.url))) {
  return readdirSync(spec, { withFileTypes: true })
    .filter((d) => d.isDirectory())
    .flatMap(({ name: program }) => {
      const traces = join(spec, program, "traces");
      const files = readdirSync(traces, { withFileTypes: true }).filter((f) => f.name.endsWith(".jsonl"));
      return files.map((f) => ({ program, path: join(traces, f.name) }));
    });
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  for (const path of process.argv.slice(2)) {
    const d = replayFile(path);
    if (d === null) {
      console.log(`${relative(".", path)}: ok`);
    } else {
      process.exitCode = 1;
      console.log(`${relative(".", path)}:${d.line}: ${d.part} differs`);
      console.log(`  trace: ${JSON.stringify(d.trace)}`);
      console.log(`  step:  ${JSON.stringify(d.step)}`);
    }
  }
}
