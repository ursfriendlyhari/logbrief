import argparse
import sys

from logbrief.analyzer import LogAnalyzer
from logbrief.parser import LogParser

LEVELS = ["INFO", "WARNING", "ERROR"]


def build_parser():
    parser = argparse.ArgumentParser(
        prog="logbrief", description="Summarize log files."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    summary_cmd = subparsers.add_parser("summary", help="Count entries by level")
    summary_cmd.add_argument("path")

    top_cmd = subparsers.add_parser("top", help="Show the most common messages")
    top_cmd.add_argument("path")
    top_cmd.add_argument("--limit", type=int, default=3)

    filter_cmd = subparsers.add_parser("filter", help="Show entries of one level")
    filter_cmd.add_argument("path")
    filter_cmd.add_argument("--level", choices=LEVELS, required=True)

    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)

    try:
        records = LogParser().parse_file(args.path)
    except FileNotFoundError:
        print(f"Error: log file not found: {args.path}", file=sys.stderr)
        return 1

    analyzer = LogAnalyzer(records)

    if args.command == "summary":
        for level, count in analyzer.level_counts().most_common():
            print(f"{level}: {count}")
    elif args.command == "top":
        for message, count in analyzer.top_messages(args.limit):
            print(f"{count}  {message}")
    elif args.command == "filter":
        for record in analyzer.by_level(args.level):
            print(f"{record.date} {record.time} {record.message}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
