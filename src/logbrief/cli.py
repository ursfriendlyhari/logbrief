import argparse
import logging
import sys

from logbrief.analyzer import LogAnalyzer
from logbrief.parser import PARSERS, LogParser

LEVELS = ["INFO", "WARNING", "ERROR"]

logger = logging.getLogger(__name__)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="logbrief", description="Summarize log files."
    )
    parser.add_argument(
        "-v", "--verbose", action="store_true", help="Show debug messages"
    )
    parser.add_argument(
        "--format",
        choices=sorted(PARSERS),
        default="space",
        help="Log line format (default: space)",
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


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.WARNING,
        format="%(levelname)s: %(message)s",
    )

    log_parser = LogParser(PARSERS[args.format]())
    try:
        records = log_parser.parse_file(args.path)
    except FileNotFoundError:
        print(f"Error: log file not found: {args.path}", file=sys.stderr)
        return 1

    logger.debug("Parsed %d records from %s", len(records), args.path)
    if log_parser.skipped:
        logger.warning("Skipped %d malformed lines", log_parser.skipped)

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
