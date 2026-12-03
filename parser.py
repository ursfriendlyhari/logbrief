from collections import namedtuple
from pathlib import Path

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
    """Return a list of LogRecord objects for every valid line in a file."""
    lines = Path(path).read_text().splitlines()
    parsed = [parse_line(line) for line in lines]
    return [record for record in parsed if record is not None]

if __name__ == "__main__":
    records = parse_file("app.log")
    print(records[0])
    print(records[0].level)