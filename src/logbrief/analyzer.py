from collections import Counter

from logbrief.parser import LogRecord


class LogAnalyzer:
    """Answer questions about a list of LogRecord objects."""

    def __init__(self, records: list[LogRecord]) -> None:
        self.records = records

    @property
    def total(self) -> int:
        return len(self.records)

    def level_counts(self) -> Counter[str]:
        return Counter(record.level for record in self.records)

    def top_messages(self, limit: int = 3) -> list[tuple[str, int]]:
        messages = Counter(record.message for record in self.records)
        return messages.most_common(limit)

    def by_level(self, level: str) -> list[LogRecord]:
        return [record for record in self.records if record.level == level]
