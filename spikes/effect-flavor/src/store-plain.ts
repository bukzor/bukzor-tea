import type { Handler } from "./core-types.ts";
import { apply, type Backend, type StoreCmd, type StoreReply } from "./store-types.ts";

/** Plain flavor: promises; failure mapped to a reply by hand (D3 by convention). */
export const plainStore =
  (db: Backend): Handler<StoreCmd, StoreReply> =>
  (cmd, reply) => {
    Promise.resolve()
      .then(() => apply(db, cmd))
      .then(reply, (e) => reply({ ok: false, error: String(e) }));
  };
