"""Command-line interface of the organizer."""

import argparse
import sys
from pathlib import Path

from . import __version__
from .organizer import execute, plan, summarize


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="organizer",
        description="Organize the files of a folder into subfolders by category.",
    )
    parser.add_argument("folder", type=Path, help="folder to organize (e.g. Downloads)")
    parser.add_argument(
        "--execute",
        action="store_true",
        help="actually move the files (without it, only simulates)",
    )
    parser.add_argument(
        "--by-date",
        action="store_true",
        help="create year/month subfolders inside each category",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    folder = args.folder.expanduser().resolve()

    if not folder.is_dir():
        print(f"Error: '{folder}' is not a valid folder.", file=sys.stderr)
        return 1

    moves = plan(folder, by_date=args.by_date)
    if not moves:
        print("Nothing to organize.")
        return 0

    mode = "EXECUTION" if args.execute else "DRY RUN (nothing will be moved)"
    print(f"Mode: {mode}\nFolder: {folder}\n")

    for m in moves:
        print(f"  {m.source.name}  ->  {m.destination.relative_to(folder)}")

    print("\nSummary:")
    for category, total in sorted(summarize(moves).items()):
        print(f"  {category:<12} {total}")
    print(f"  {'Total':<12} {len(moves)}")

    if args.execute:
        execute(moves)
        print("\nDone.")
    else:
        print("\nUse --execute to apply.")
    return 0