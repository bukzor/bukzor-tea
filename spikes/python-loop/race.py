"""Hammers a loop from 8 threads with the thread check removed.

Prerequisite: `uv run python mutate.py no-thread-check`. Prints whether
updates ran concurrently, on which threads, and whether messages were lost or
stranded in the queue.
"""

import sys
import threading
import time

sys.path.insert(0, "trash/no-thread-check")
from tea import NONE, Loop, Program

sys.setswitchinterval(1e-6)
seen: list[object] = []
inside, peak, threads = [0], [0], set[int]()


def update(m: object, n: int) -> tuple[int, object]:
    inside[0] += 1
    peak[0] = max(peak[0], inside[0])
    threads.add(threading.get_ident())
    time.sleep(0)  # yields the GIL, as any real update that allocates may
    seen.append(m)
    inside[0] -= 1
    return n + 1, NONE


h = Loop(Program((0, NONE), update, lambda _: NONE), {}, {})
N, T = 2000, 8
ts = [
    threading.Thread(target=lambda: [h.dispatch(1) for _ in range(N)]) for _ in range(T)
]
for t in ts:
    t.start()
for t in ts:
    t.join()
stranded = len(h._queue)  # pyright: ignore[reportPrivateUsage]
print(
    f"main_ran_update={threading.main_thread().ident in threads}",
    f"peak_concurrent_updates={peak[0]} update_threads={len(threads)}",
    f"stranded={stranded} dispatched={N * T} updates_run={len(seen)}",
    f"lost_model_increments={len(seen) - h.model}",
)
