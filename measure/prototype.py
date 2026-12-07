"""A crude, syntactic approximation of "what must a reader resolve, per part".

Per top-level definition of a package (tests excluded):

- closure: the package's other definitions it names, transitively: what must
  be read to read it. A type parameter is no definition, so it costs nothing.
- branches: the points at which it tells its inputs apart (`isinstance`,
  `match` arms, `if`, handlers).
- wide: its mentions of `object`: an input it may tell apart without limit.
- mutable: the attributes it assigns on `self`: state it carries between calls.

Usage: score.py DIR [--rows]
"""

import ast
import sys
from collections.abc import Iterator, Mapping
from dataclasses import dataclass
from pathlib import Path

BRANCHES = (ast.If, ast.IfExp, ast.match_case, ast.ExceptHandler)


@dataclass(frozen=True)
class Row:
    name: str
    closure: int
    branches: int
    wide: int
    mutable: int

    @property
    def score(self) -> int:
        """Arbitrary weights, to be calibrated: see the caller's report."""
        return (1 + self.branches + self.wide) * (1 + self.mutable) + self.closure


def definitions(tree: ast.Module) -> Iterator[tuple[str, ast.AST]]:
    for node in tree.body:
        match node:
            case ast.ClassDef(name=name) | ast.FunctionDef(name=name):
                yield name, node
            case ast.TypeAlias(name=ast.Name(id=name)):
                yield name, node
            case ast.Assign(targets=[ast.Name(id=name)]):
                yield name, node
            case ast.AnnAssign(target=ast.Name(id=name)):
                yield name, node
            case _:
                pass


def names(node: ast.AST) -> set[str]:
    return {n.id for n in ast.walk(node) if isinstance(n, ast.Name)}


def branches(node: ast.AST) -> int:
    count = 0
    for n in ast.walk(node):
        if isinstance(n, BRANCHES):
            count += 1
        elif isinstance(n, ast.comprehension):
            count += len(n.ifs)
        elif isinstance(n, ast.Call) and names(n.func) == {"isinstance"}:
            count += 1
    return count


def wide(node: ast.AST) -> int:
    return sum(isinstance(n, ast.Name) and n.id == "object" for n in ast.walk(node))


def mutable(node: ast.AST) -> int:
    return len(
        {
            n.attr
            for n in ast.walk(node)
            if isinstance(n, ast.Attribute)
            and isinstance(n.ctx, ast.Store)
            and names(n.value) <= {"self", "performer"}
        }
    )


def closure(name: str, uses: Mapping[str, set[str]]) -> set[str]:
    seen: set[str] = set()
    todo = [name]
    while todo:
        for used in uses[todo.pop()] - seen:
            seen.add(used)
            todo.append(used)
    return seen - {name}


def rows(sources: Mapping[str, str]) -> list[Row]:
    defined = {
        name: node
        for source in sources.values()
        for name, node in definitions(ast.parse(source))
    }
    uses = {name: names(node) & defined.keys() for name, node in defined.items()}
    return [
        Row(name, len(closure(name, uses)), branches(node), wide(node), mutable(node))
        for name, node in defined.items()
    ]


def main() -> None:
    directory = Path(sys.argv[1])
    sources = {
        str(path): path.read_text()
        for path in sorted(directory.glob("*.py"))
        if not path.name.endswith("_test.py")
    }
    table = sorted(rows(sources), key=lambda row: -row.score)
    if "--rows" in sys.argv:
        print(f"{'score':>5} {'clos':>4} {'br':>3} {'wide':>4} {'mut':>3}  name")
        for r in table:
            print(
                f"{r.score:5} {r.closure:4} {r.branches:3} {r.wide:4} {r.mutable:3}  {r.name}"
            )
    total = sum(r.score for r in table)
    top = max(table, key=lambda r: r.score)
    print(f"parts={len(table)} total={total} max={top.score}({top.name})")


if __name__ == "__main__":
    main()
