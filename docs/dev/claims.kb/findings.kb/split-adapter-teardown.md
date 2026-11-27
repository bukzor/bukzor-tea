---
label: SPLIT_ADAPTER_TEARDOWN
standing: bare
verify: >-
  cd spikes/worker-split && pnpm install && node --input-type=module -e '
  import assert from "node:assert/strict";
  import { serve } from "./src/split.ts";
  let deliver; const port={postMessage(){},on:(_e,f)=>{deliver=f}};
  let stopped=0;
  const s=serve(port,{},{tick:()=>()=>{stopped++}},()=>{});
  deliver({kind:"start",id:0,sub:{type:"tick"}});
  assert.equal(s.running(),1); assert.equal(stopped,0);
  s.close();
  assert.equal(stopped,1); assert.equal(s.running(),0);'
---

# A source on the far side of a split keeps running unless the adapter tears it down

When `update` runs in a worker and the sources run on the main thread,
a worker that dies without sending `stop` leaves the main-side sources
running. The only thing that stops them is the effect-side adapter's own
`close()`, which stops every running interpreter. The spike found this
when its benchmark hung on a live interval timer.

The check above starts a source through the effect-side adapter, shows
it still running with no stop message, then shows `close()` stopping it.
It exercises the adapter alone, with a fake port; the original hang came
from a real terminated worker.

The spec's F9 does not mention the case because it assumes one side.

Evidence: [leaks][leaks].

[leaks]: ../../../../spikes/worker-split/README.md#leaks-when-a-reply-never-comes
