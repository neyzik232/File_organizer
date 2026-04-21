# main.py — Entry point: console menu and user interaction

from pathlib import Path

from organizer import organize, print_summary
from utils import validate_path


def print_header():
    print("\n" + "═" * 42)
    print("   File Organizer")
    print("═" * 42)


def print_menu(source: Path | None, destination: Path | None, mode: str, rename: bool):
    print(f"""
  Source      : {source or "Not set"}
  Destination : {destination or "Not set"}
  Mode        : {mode.upper()}
  Rename      : {"ON" if rename else "OFF"}

  ─────────────────────────────────────────
  1. Set source folder
  2. Set destination folder
  3. Preview organization
  4. Organize files
  5. Toggle mode  (current: {mode.upper()})
  6. Toggle rename (current: {"ON" if rename else "OFF"})
  7. Exit
  ─────────────────────────────────────────""")


def get_input(prompt: str) -> str:
    return input(f"  {prompt} ").strip()


def main():
    source: Path | None = None
    destination: Path | None = None
    mode = "move"
    rename = False

    print_header()

    while True:
        print_menu(source, destination, mode, rename)
        choice = get_input("Choose an option [1-7]:")

        if choice == "1":
            raw = get_input("Enter source folder path:")
            result = validate_path(raw)
            if result:
                source = result
                print(f"  Source set to: {source}")

        elif choice == "2":
            raw = get_input("Enter destination folder path:")
            result = validate_path(raw)
            if result:
                destination = result
                print(f"  Destination set to: {destination}")

        elif choice == "3":
            if not source or not destination:
                print("  [!] Please set both source and destination folders first.")
            else:
                summary = organize(source, destination, mode="preview", rename=rename)
                print_summary(summary, mode="preview")

        elif choice == "4":
            if not source or not destination:
                print("  [!] Please set both source and destination folders first.")
            else:
                summary = organize(source, destination, mode=mode, rename=rename)
                print_summary(summary, mode)

        elif choice == "5":
            mode = "copy" if mode == "move" else "move"
            print(f"  Mode switched to: {mode.upper()}")

        elif choice == "6":
            rename = not rename
            print(f"  Rename option: {'ON' if rename else 'OFF'}")

        elif choice == "7":
            print("\n  Goodbye!\n")
            break

        else:
            print("  [!] Invalid option. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
