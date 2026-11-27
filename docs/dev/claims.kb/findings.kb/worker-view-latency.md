---
label: WORKER_VIEW_LATENCY
standing: bare
verify: cd spikes/worker-split && pnpm install && pnpm bench | grep -o 'p95=[0-9.]*' | cut -d= -f2 | paste -sd' ' | awk '{exit !($2>$1)}'
---

# Posting the view from a worker is slower than rendering in-process

Running `update` in a worker and posting each view to the main thread is
slower at the 95th percentile than running in-process, and the view can
never arrive within the same animation-frame callback that caused it, so
it is drawn one frame later. That one frame is by construction (the post
is asynchronous), not a measurement. The check above asserts only that
the worker's 95th percentile is the larger.

The numbers vary by machine and run. The README recorded 95th
percentiles of 3 to 4 ms and maxima up to 21 ms in the worker, against
0.2 to 0.3 ms in-process. A re-run on 2026-11-27 gave 1.1 ms and 4 ms. A
median under 1 ms fits a 16 ms frame, but an occasional tail may drop one.

Measured in Node `worker_threads` with a 16 ms interval standing in for
`requestAnimationFrame`. A browser Web Worker, and the arrangement that
puts the whole runtime and the GPU in the worker through
`OffscreenCanvas`, were not tested.

Evidence: [view placement][vp].

[vp]: ../../../../spikes/worker-split/README.md#view-placement-and-frame-round-trips-pnpm-bench
