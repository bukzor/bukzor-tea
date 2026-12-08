"""Copy the checker's typeshed to DEST, dropping the effectful builtins from builtins.pyi."""

import re
import shutil
import sys
from pathlib import Path

import basedpyright

WITHHELD = {"open", "print", "input", "eval", "exec", "breakpoint", "compile", "__import__"}
ENDS_A_DEF = re.compile(r":\s*\.\.\.\s*(#.*)?$")


def main(dest: Path) -> None:
    source = next(Path(basedpyright.__file__).parent.rglob("typeshed-fallback"))
    shutil.copytree(source, dest, dirs_exist_ok=True)
    stub = dest / "stdlib" / "builtins.pyi"
    lines = stub.read_text().splitlines(keepends=True)
    kept: list[str] = []
    i = 0
    while i < len(lines):
        match = re.match(r"(?:async )?def (\w+)\(", lines[i])
        if match and match.group(1) in WITHHELD:
            while kept and kept[-1].startswith("@"):
                kept.pop()
            while not ENDS_A_DEF.search(lines[i]):
                i += 1
            i += 1
            continue
        kept.append(lines[i])
        i += 1
    stub.write_text("".join(kept))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
