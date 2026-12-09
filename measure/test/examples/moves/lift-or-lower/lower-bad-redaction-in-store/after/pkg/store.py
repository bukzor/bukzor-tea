import re
from dataclasses import dataclass, field

SECRET = re.compile(r"(password|token)=\S+")


@dataclass
class LogStore:
    lines: list[str] = field(default_factory=list[str])

    def append(self, line: str) -> None:
        self.lines.append(line)

    def read(self, raw: bool = False) -> list[str]:
        if raw:
            return list(self.lines)
        return [SECRET.sub(r"\1=***", line) for line in self.lines]
