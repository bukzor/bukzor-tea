import assert from "node:assert/strict";
import { globSync, readFileSync } from "node:fs";
import { describe, it } from "node:test";
import { fileURLToPath } from "node:url";

import * as testing from "./tea/testing.ts";
import { SPEC, TRACES } from "./traces.ts";

describe("the traces", () => {
  it("are every trace under spec/", () => {
    const onDisk = globSync("*/traces/*.jsonl", { cwd: fileURLToPath(SPEC) });

    assert.deepEqual(TRACES.map((trace) => trace.path).sort(), onDisk.sort());
  });

  for (const trace of TRACES) {
    it(`replays ${trace.path} read back from disk`, () => {
      const lines = readFileSync(new URL(trace.path, SPEC), "utf8").trimEnd().split("\n");
      const read = lines.map((line) => testing.fromJson(line, trace.known));

      assert.deepEqual([...trace.divergences(read)], []);
    });
  }
});
