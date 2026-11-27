import assert from "node:assert/strict";
import { test } from "node:test";
import type { Handler } from "../src/core-types.ts";
import { effectStore } from "../src/store-effect.ts";
import { plainStore } from "../src/store-plain.ts";
import type { Backend, StoreCmd, StoreReply } from "../src/store-types.ts";

const call = (h: Handler<StoreCmd, StoreReply>, cmd: StoreCmd) =>
  new Promise<StoreReply>((resolve) => h(cmd, resolve));

/** One test body, run against any implementation of the store command. */
const conformance = (name: string, make: (db: Backend) => Handler<StoreCmd, StoreReply>) =>
  test(`store conformance: ${name}`, async () => {
    const db: Backend = new Map();
    const h = make(db);
    assert.deepEqual(await call(h, { type: "store/get", key: "a" }), { ok: true, value: null });
    assert.deepEqual(await call(h, { type: "store/put", key: "a", value: "1" }), { ok: true, value: "1" });
    assert.deepEqual(await call(h, { type: "store/get", key: "a" }), { ok: true, value: "1" });
    assert.equal(db.get("a"), "1");
    // failure is a reply, not a rejection or a throw
    assert.deepEqual(await call(h, { type: "store/get", key: "" }), { ok: false, error: "Error: empty key" });
  });

conformance("plain (promises)", plainStore);
conformance("effect (fromEffect)", effectStore);
