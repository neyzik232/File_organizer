# organizer.py — Core logic: scanning, categorizing, and organizing files

import shutil
from pathlib import Path

from categorizer import get_category
from config import OUTPUT_FOLDER
from utils import is_hidden, clean_filename, resolve_duplicate


def scan_files(source: Path) -> list[Path]:
    """Recursively scan source folder and return all non-hidden files."""
    files = []
    for item in source.rglob("*"):
        if item.is_file() and not is_hidden(item):
            files.append(item)
    return files


def organize(
    source: Path,
    destination: Path,
    mode: str = "preview",
    rename: bool = False,
) -> dict:
    """
    Organize files from source into destination.

    Parameters:
        source      — folder to scan
        destination — where Organized_Files/ will be created
        mode        — "preview", "move", or "copy"
        rename      — if True, clean up filenames before placing them

    Returns a summary dict with counts.
    """
    files = scan_files(source)
    output_root = destination / OUTPUT_FOLDER

    summary = {
        "total": len(files),
        "processed": 0,
        "skipped": 0,
        "errors": 0,
    }

    if not files:
        print("\n  No files found in the source folder.")
        return summary

    print(f"\n  Found {len(files)} file(s). Mode: {mode.upper()}\n")

    for file in files:
        category = get_category(file)
        category_dir = output_root / category

        # Build the final filename
        filename = file.name
        if rename:
            stem = clean_filename(file.stem)
            filename = stem + file.suffix

        target = category_dir / filename

        # Preview mode — just print, don't touch anything
        if mode == "preview":
            print(f"  [Preview] {file.name}  →  {category}/{filename}")
            summary["processed"] += 1
            continue

        # Move / Copy modes
        try:
            category_dir.mkdir(parents=True, exist_ok=True)
            target = resolve_duplicate(target)

            if mode == "move":
                shutil.move(str(file), str(target))
                print(f"  Moving file:  {file.name}  →  {category}/{target.name}")
            elif mode == "copy":
                shutil.copy2(str(file), str(target))
                print(f"  Copying file: {file.name}  →  {category}/{target.name}")

            summary["processed"] += 1

        except PermissionError:
            print(f"  [Skipped] Permission denied: {file.name}")
            summary["skipped"] += 1
        except Exception as e:
            print(f"  [Error] {file.name}: {e}")
            summary["errors"] += 1

    return summary


def print_summary(summary: dict, mode: str) -> None:
    """Print a formatted summary after organizing."""
    action = "Previewed" if mode == "preview" else ("Moved" if mode == "move" else "Copied")
    print("\n" + "─" * 42)
    print("  Summary")
    print("─" * 42)
    print(f"  Total scanned : {summary['total']}")
    print(f"  {action:13} : {summary['processed']}")
    print(f"  Skipped       : {summary['skipped']}")
    print(f"  Errors        : {summary['errors']}")
    print("─" * 42)
