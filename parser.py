from pathlib import Path


def parse_line(line):
    """Split a log line into date, time, level and message.

    Return None if the line doesn't have all four parts.
    """
    parts = line.split(maxsplit=3)
    if len(parts) != 4:
        return None
    date, time, level, message = parts
    return date, time, level, message


lines = Path("app.log").read_text().splitlines()
parsed = [parse_line(line) for line in lines]
print(parsed)
records = [record for record in parsed if record is not None]
print(len(records))