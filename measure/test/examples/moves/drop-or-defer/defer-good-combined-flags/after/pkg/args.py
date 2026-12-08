from collections.abc import Sequence
from dataclasses import dataclass, field


@dataclass
class Options:
    verbose: bool = False
    force: bool = False
    output: str | None = None
    paths: list[str] = field(default_factory=list[str])


def parse(argv: Sequence[str]) -> Options:
    """Options from the arguments, each flag its own: `-v -f -o out`. Combined flags (`-vf`) are deferred."""
    options = Options()
    args = iter(argv)
    for arg in args:
        match arg:
            case "-v":
                options.verbose = True
            case "-f":
                options.force = True
            case "-o":
                options.output = next(args)
            case _ if arg.startswith("-"):
                raise ValueError(arg)
            case _:
                options.paths.append(arg)
    return options
