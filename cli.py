"""Command-line interface for the chess time-control calculator."""

import argparse
import json
import sys

from chess_clock import compute_time_control, format_time_control


def build_parser():
    parser = argparse.ArgumentParser(
        prog="chess-clock",
        description=(
            "Compute chess time controls: total time, increment per move, "
            "and moves per session for over-the-board and online play."
        ),
    )
    parser.add_argument(
        "--total",
        type=float,
        required=True,
        help="Base clock time in minutes (e.g. 90).",
    )
    parser.add_argument(
        "--increment",
        type=float,
        default=0.0,
        help="Time added after each move, in seconds (e.g. 30).",
    )
    parser.add_argument(
        "--moves",
        type=int,
        required=True,
        help="Number of moves in the session (e.g. 40).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit machine-readable JSON instead of plain text.",
    )
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        result = compute_time_control(args.total, args.increment, args.moves)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(format_time_control(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
