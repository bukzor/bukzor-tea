// What postMessage's structured clone does to realistic command, subscription and reply values.
// MessageChannel uses the same serializer as Worker.postMessage.
import assert from "node:assert/strict";
import { test } from "node:test";
import { MessageChannel, receiveMessageOnPort } from "node:worker_threads";
import * as elm from "../src/core-elm.ts";
import * as fo from "../src/core-fo.ts";

function cross<T>(value: T, transfer: ArrayBuffer[] = []): T {
  const { port1, port2 } = new MessageChannel();
  try {
    port1.postMessage(value, transfer);
    return receiveMessageOnPort(port2)!.message as T;
  } finally {
    port1.close();
  }
}
const cloneError = { name: "DataCloneError" };

test("an Elm-style command or subscription cannot cross at all", () => {
  const c = elm.cmd({ type: "random", max: 6 }, (value: number) => ({ type: "Rolled", value }));
  assert.throws(() => cross(c), cloneError);
  assert.throws(() => cross(elm.sub("tick", { type: "every", ms: 1 }, (r) => r)), cloneError);
});

test("a first-order command crosses intact and stays structurally equal", () => {
  const c = fo.tag("Child", fo.batch(fo.tag("Rolled", { type: "random", max: 6 }), fo.none));
  const back = cross(c);
  assert.notEqual(back, c);
  assert.deepEqual(back, c);
  assert.equal(JSON.stringify(back), JSON.stringify(c));
});

test("a class instance arrives as a plain object: prototype and methods gone", () => {
  class Point {
    x: number;
    constructor(x: number) {
      this.x = x;
    }
    norm() {
      return Math.abs(this.x);
    }
  }
  const back = cross({ p: new Point(-2) }).p;
  assert.equal(back instanceof Point, false);
  assert.equal(Object.getPrototypeOf(back), Object.prototype);
  assert.equal((back as { norm?: unknown }).norm, undefined);
  assert.deepEqual({ ...back }, { x: -2 });
});

test("undefined fields survive the clone, unlike JSON", () => {
  const back = cross({ type: "idb/get", key: undefined, list: [undefined] });
  assert.equal("key" in back, true);
  assert.equal(back.list.length, 1);
  assert.equal(JSON.stringify(back), '{"type":"idb/get","list":[null]}');
});

test("Date, Map, Set, Error and bigint survive with their types", () => {
  const back = cross({ d: new Date(5), m: new Map([[1, 2]]), s: new Set([3]), e: new RangeError("x"), n: 7n });
  assert.equal(back.d instanceof Date && back.d.getTime(), 5);
  assert.deepEqual([...back.m], [[1, 2]]);
  assert.deepEqual([...back.s], [3]);
  assert.equal(back.e instanceof RangeError && back.e.message, "x");
  assert.equal(back.n, 7n);
});

test("a custom Error subclass degrades to its nearest built-in", () => {
  class IdbError extends Error {
    code = 42;
  }
  const back = cross(new IdbError("quota"));
  assert.equal(back instanceof IdbError, false);
  assert.equal(back instanceof Error && back.message, "quota");
  assert.equal((back as unknown as { code?: number }).code, undefined);
});

test("getters are read once and become plain fields; symbols are rejected", () => {
  let reads = 0;
  const back = cross({
    get lazy() {
      return ++reads;
    },
  });
  assert.deepEqual(Object.getOwnPropertyDescriptor(back, "lazy")?.value, 1);
  assert.throws(() => cross({ s: Symbol("k") }), cloneError);
});

test("every IDBValidKey shape from Addendum A.2 crosses", () => {
  const key = [1, "a", new Date(0), new Uint8Array([9]).buffer, [2, "b"]];
  const back = cross({ type: "idb/get", db: "d", store: "s", key });
  assert.deepEqual(back.key, key);
  assert.equal(back.key[3] instanceof ArrayBuffer, true);
});

test("a transferred ArrayBuffer is detached on the sending side", () => {
  const buf = new ArrayBuffer(8);
  const back = cross({ type: "gpu/write", buf }, [buf]);
  assert.equal(buf.byteLength, 0);
  assert.equal(back.buf.byteLength, 8);
});

test("JSON as a structural key conflates values that the clone keeps distinct", () => {
  const a = { type: "watch", ids: new Set([1]), at: new Date(0) };
  const b = { type: "watch", ids: new Set([2]), at: new Date(0) };
  assert.equal(JSON.stringify(a), JSON.stringify(b)); // Sets stringify as {}
  assert.notDeepEqual(cross(a), cross(b));
  assert.notEqual(JSON.stringify({ type: "t", a: 1, b: 2 }), JSON.stringify({ b: 2, type: "t", a: 1 }));
});
