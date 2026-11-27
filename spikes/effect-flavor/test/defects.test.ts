import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { test } from "node:test";

const run = (variant: string) =>
  execFileSync("node", ["--experimental-strip-types", "test/fixtures/defect.ts", variant], {
    encoding: "utf8",
  });

test("A.3 as written: a defect inside Effect.sync vanishes silently", () => {
  assert.equal(run("plain"), "DONE\n");
});

test("effect-defects.ts: the same defect becomes an uncaught exception", () => {
  assert.equal(run("surfacing"), "UNCAUGHT Error: boom\nDONE\n");
});
