"""What each layer does with yen where it expects dollars, at run time: no checker sees it.

`across-currencies.py TREE [CHILD_TREE]` imports every layer from TREE, but the
child from CHILD_TREE (default TREE), and prints, per operation, whether it
refused the yen. Run with a `before` tree as CHILD_TREE, it shows the child as
it stood before the change, against the new money.
"""

import sys
from collections.abc import Callable
from pathlib import Path

LAYERS = ("money", "iou", "store", "child")


def put_on_path(tree: Path, child_tree: Path) -> None:
    for layer in LAYERS:
        sys.path.insert(0, str((child_tree if layer == "child" else tree) / layer / "src"))


def outcome(operation: Callable[[], object]) -> str:
    try:
        return f"gave {operation()}"
    except ValueError as error:
        return f"refused: {type(error).__name__}"


def main(tree: Path, child_tree: Path) -> None:
    put_on_path(tree, child_tree)
    from bkz.strict.child import child
    from bkz.strict.iou import iou
    from bkz.strict.money import money
    from bkz.strict.store import store

    yen = money.Amount(1000, money.JPY)
    dollar = money.Bill.ONE.value_of()
    write = getattr(iou, "write", iou.IOU)  # the wrapping variant constructs a note by `write`
    item = getattr(store, "item", store.Item)
    jars = child.Jars(spend=dollar, save=dollar, give=dollar)
    operations: dict[str, Callable[[], object]] = {
        "iou: repay a dollar note in yen": lambda: iou.repay(write("Dad", "Sam", dollar), yen),
        "store: pay for a dollar item in yen": lambda: store.pay(item("gum", dollar), yen),
        "child: buy from the dollar spend jar in yen": lambda: child.buy(jars, item("gum", yen), yen),
        "child: worth, holding a claim in yen": lambda: child.worth(jars, [child.Claim("Grandma", yen)]),
    }
    for name, operation in operations.items():
        print(f"{name}: {outcome(operation)}")


if __name__ == "__main__":
    args = [Path(arg).resolve() for arg in sys.argv[1:]]
    main(args[0], args[1] if len(args) > 1 else args[0])
