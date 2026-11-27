// One command type shared by both flavors. An in-memory Map stands in for IndexedDB.
export type StoreCmd =
  | { type: "store/get"; key: string }
  | { type: "store/put"; key: string; value: string };
export type StoreReply =
  | { ok: true; value: string | null }
  | { ok: false; error: string };
export type Backend = Map<string, string>;

/** The one piece of logic both flavors wrap. Throws on an empty key. */
export const apply = (db: Backend, cmd: StoreCmd): StoreReply => {
  if (cmd.key === "") throw new Error("empty key");
  if (cmd.type === "store/put") db.set(cmd.key, cmd.value);
  return { ok: true, value: db.get(cmd.key) ?? null };
};
