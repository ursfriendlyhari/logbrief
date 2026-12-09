from collections import Counter, namedtuple
import sys

LogRecord = namedtuple("LogRecord", ["date", "time", "level", "message"])


def parse_line(line):
    """Parse a log line into a LogRecord.

    Return None if the line doesn't have all four parts.
    """
    parts = line.split(maxsplit=3)
    if len(parts) != 4:
        return None
    return LogRecord(*parts)


def parse_file(path):
    """Return a list of LogRecord objects for every valid line in a file.

    Reads one line at a time, so the whole file never has to fit in memory.
    """
    records = []
    with open(path, encoding="utf-8") as file:
        for line in file:
            record = parse_line(line.strip())
            if record is not None:
                records.append(record)
    return records


def count_levels(records):
    """Return a Counter of how many records each log level has."""
    return Counter(record.level for record in records)


class LogParser:
    """Parse log files and remember how many lines were skipped."""

    def __init__(self):
        self.skipped = 0

    def parse_file(self, path):
        records = []
        with open(path, encoding="utf-8") as file:
            for line in file:
                record = parse_line(line.strip())
                if record is None:
                    self.skipped += 1
                else:
                    records.append(record)
        return records


if __name__ == "__main__":
    try:
        records = parse_file("app.log")
    except FileNotFoundError:
        print("Error: log file not found: app.log", file=sys.stderr)
        sys.exit(1)
    print(count_levels(records))
