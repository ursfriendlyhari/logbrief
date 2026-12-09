from collections import Counter


class LogAnalyzer:
    """Answer questions about a list of LogRecord objects."""

    def __init__(self, records):
        self.records = records

    @property
    def total(self):
        return len(self.records)

    def level_counts(self):
        return Counter(record.level for record in self.records)

    def top_messages(self, limit=3):
        messages = Counter(record.message for record in self.records)
        return messages.most_common(limit)

    def by_level(self, level):
        return [record for record in self.records if record.level == level]
