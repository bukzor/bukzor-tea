from collections.abc import Sequence
from dataclasses import dataclass, field


@dataclass
class Options:
    verbose: bool = False
    force: bool = False
    output: str | None = None
    paths: list[str] = field(default_factory=list[str])


def parse(argv: Sequence[str]) -> Options:
    """Options from the arguments, short flags alone or combined: `-v -f -o out`, `-vf -oout`."""
    options = Options()
    args = iter(argv)
    for arg in args:
        if not arg.startswith("-"):
            options.paths.append(arg)
            continue
        letters = arg[1:]
        for i, letter in enumerate(letters):
            match letter:
                case "v":
                    options.verbose = True
                case "f":
                    options.force = True
                case "o":
                    options.output = letters[i + 1 :] or next(args)
                    break
                case _:
                    raise ValueError(arg)
    return options
