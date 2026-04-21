# categorizer.py — Determines the category of a file based on its extension

from pathlib import Path
from config import FILE_CATEGORIES, DEFAULT_CATEGORY


def get_category(file_path: Path) -> str:
    """Return the category name for a given file based on its extension."""
    extension = file_path.suffix.lower()

    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category

    return DEFAULT_CATEGORY
