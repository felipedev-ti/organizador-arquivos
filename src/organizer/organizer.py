"""Core of the organizer: plan and execute file moves."""

import shutil
from collections import Counter
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

from .categories import category_of

# Incomplete downloads and system files must not be moved.
IGNORED_EXTENSIONS = {".crdownload", ".part", ".tmp"}
IGNORED_NAMES = {"desktop.ini", "thumbs.db"}


@dataclass(frozen=True)
class Move:
    """A file that will be moved from `source` to `destination`."""

    source: Path
    destination: Path
    category: str


def _free_destination(destination: Path, reserved: set[Path]) -> Path:
    """Avoid overwriting: photo.jpg becomes photo (1).jpg, photo (2).jpg..."""
    candidate = destination
    counter = 1
    while candidate.exists() or candidate in reserved:
        candidate = destination.with_name(f"{destination.stem} ({counter}){destination.suffix}")
        counter += 1
    return candidate


def _should_ignore(file: Path) -> bool:
    return (
        file.name.startswith(".")
        or file.name.lower() in IGNORED_NAMES
        or file.suffix.lower() in IGNORED_EXTENSIONS
    )


def plan(folder: Path, by_date: bool = False) -> list[Move]:
    """Build the list of moves without changing anything on disk."""
    moves: list[Move] = []
    reserved: set[Path] = set()

    for file in sorted(folder.iterdir()):
        if not file.is_file() or _should_ignore(file):
            continue

        category = category_of(file)
        target_folder = folder / category
        if by_date:
            date = datetime.fromtimestamp(file.stat().st_mtime)
            target_folder = target_folder / f"{date:%Y}" / f"{date:%m}"

        destination = _free_destination(target_folder / file.name, reserved)
        reserved.add(destination)
        moves.append(Move(file, destination, category))

    return moves


def execute(moves: list[Move]) -> None:
    """Actually move the files in the plan."""
    for move in moves:
        move.destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(move.source), str(move.destination))


def summarize(moves: list[Move]) -> Counter:
    """Count how many files go to each category."""
    return Counter(m.category for m in moves)