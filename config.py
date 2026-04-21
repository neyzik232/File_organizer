# config.py — File category definitions and app settings

FILE_CATEGORIES = {
    "Images":    [".jpg", ".jpeg", ".png", ".webp", ".gif"],
    "Documents": [".pdf", ".txt", ".docx", ".xlsx"],
    "Code":      [".py", ".js", ".html", ".css", ".json"],
    "Archives":  [".zip", ".rar", ".7z"],
    "Audio":     [".mp3", ".wav"],
    "Video":     [".mp4", ".mov", ".mkv"],
}

# Files that don't match any category above go here
DEFAULT_CATEGORY = "Other"

# Output folder name created inside the destination
OUTPUT_FOLDER = "Organized_Files"

# Default mode: "move", "copy", or "preview"
DEFAULT_MODE = "preview"
