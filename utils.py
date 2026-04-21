# utils.py — Helper functions for path validation, renaming, and duplicate handling

import re
from pathlib import Path


def is_hidden(file_path: Path) -> bool:
    """Return True if the file or any parent folder is hidden (starts with a dot)."""
    return any(part.startswith(".") for part in file_path.parts)


def clean_filename(name: str) -> str:
    """
    Clean up a filename:
    - Replace spaces with underscores
    - Collapse multiple underscores into one
    - Strip leading/trailing underscores
    """
    name = name.strip()
    name = re.sub(r"\s+", "_", name)          # spaces → underscores
    name = re.sub(r"_+", "_", name)           # collapse multiple underscores
    name = name.strip("_")
    return name


def resolve_duplicate(destination: Path) -> Path:
    """
    If a file already exists at `destination`, append a counter suffix
    to make the filename unique: file.jpg → file_1.jpg → file_2.jpg
    """
    if not destination.exists():
        return destination

    stem = destination.stem
    suffix = destination.suffix
    parent = destination.parent
    counter = 1

    while True:
        new_name = f"{stem}_{counter}{suffix}"
        candidate = parent / new_name
        if not candidate.exists():
            return candidate
        counter += 1


def validate_path(path_str: str) -> Path | None:
    """
    Validate that a path string points to an existing directory.
    Returns a Path object on success, None on failure.
    """
    path = Path(path_str.strip())
    if not path.exists():
        print(f"  [Error] Path does not exist: {path}")
        return None
    if not path.is_dir():
        print(f"  [Error] Path is not a directory: {path}")
        return None
    return path
