"""Writes trash/<name>/ holding tea.py with one named mutation, plus the tests.

Run the tests against it with `cd trash/<name> && uv run --project ../.. pytest`.
"""

import pathlib
import shutil
import sys
from collections.abc import Callable


def inline_perform_one(src: str) -> str:
    """The literal port of run.ts: per-command state declared in the loop body."""
    start, mid = src.index("    def _perform(self"), src.index("    def _perform_one(")
    end = src.index("    def _reconcile(")
    body = src[mid:end].split("\n", 1)[1].rstrip("\n")
    head = "    def _perform(self, cmd: object) -> None:\n"
    head += "        for tags, desc in leaves(cmd):\n"
    head += "            send = self._route(tags)\n"
    indented = "\n".join("    " + line if line else line for line in body.splitlines())
    return src[:start] + head + indented + "\n\n" + src[end:]


def replacing(old: str, new: str) -> Callable[[str], str]:
    def mutate(src: str) -> str:
        assert src.count(old) == 1, old
        return src.replace(old, new)

    return mutate


MUTANTS = {
    "late-binding": inline_perform_one,
    "no-preassign": replacing(
        "        cancel: Cancel | None = None  # a synchronous reply runs before this is assigned\n",
        "",
    ),
    "no-fail-stop": replacing(
        "            self.stop()\n            raise\n", "            raise\n"
    ),
    "no-thread-check": replacing(
        "        if threading.get_ident() != self._owner:\n", "        if False:\n"
    ),
    "no-exit-raise": replacing("            raise self.error\n", "            pass\n"),
}


def main() -> None:
    name = sys.argv[1]
    out = pathlib.Path("trash") / name
    out.mkdir(parents=True, exist_ok=True)
    (out / "tea.py").write_text(MUTANTS[name](pathlib.Path("tea.py").read_text()))
    shutil.copy("tea_test.py", out / "tea_test.py")


if __name__ == "__main__":
    main()
