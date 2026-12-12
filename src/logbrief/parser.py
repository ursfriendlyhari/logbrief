from abc import ABC, abstractmethod
from dataclasses import dataclass

VALID_LEVELS = {"INFO", "WARNING", "ERROR"}


@dataclass(frozen=True)
class LogRecord:
    date: str
    time: str
    level: str
    message: str


class BaseParser(ABC):
    """Turns one line of text into a LogRecord."""

    @abstractmethod
    def parse_line(self, line: str) -> LogRecord | None:
        """Return a LogRecord, or None if the line is malformed."""


class SpaceParser(BaseParser):
    """Format: 2026-12-01 09:02:30 ERROR Failed to load config"""

    def parse_line(self, line: str) -> LogRecord | None:
        parts = line.split(maxsplit=3)
        if len(parts) != 4:
            return None
        if parts[2] not in VALID_LEVELS:
            return None
        return LogRecord(*parts)


class CommaParser(BaseParser):
    """Format: 2026-12-01T09:02:30,ERROR,Failed to load config"""

    def parse_line(self, line: str) -> LogRecord | None:
        parts = line.split(",", maxsplit=2)
        if len(parts) != 3 or "T" not in parts[0] or parts[1] not in VALID_LEVELS:
            return None
        date, time = parts[0].split("T", maxsplit=1)
        return LogRecord(date, time, parts[1], parts[2])


PARSERS: dict[str, type[BaseParser]] = {"space": SpaceParser, "comma": CommaParser}


class LogParser:
    """Read a log file and remember how many lines were skipped."""

    def __init__(self, line_parser: BaseParser | None = None) -> None:
        self.line_parser = line_parser or SpaceParser()
        self.skipped = 0

    def parse_file(self, path: str) -> list[LogRecord]:
        records: list[LogRecord] = []
        with open(path, encoding="utf-8") as file:
            for line in file:
                record = self.line_parser.parse_line(line.strip())
                if record is None:
                    self.skipped += 1
                else:
                    records.append(record)
        return records
