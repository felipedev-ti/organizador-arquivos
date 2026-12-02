"""Mapping of file extensions to categories."""

from pathlib import Path

CATEGORIES: dict[str, set[str]] = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".svg"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".odt", ".xls", ".xlsx", ".ppt", ".pptx", ".csv"},
    "Videos": {".mp4", ".mkv", ".avi", ".mov", ".wmv"},
    "Audio": {".mp3", ".wav", ".flac", ".ogg", ".m4a"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Code": {".py", ".c", ".cpp", ".h", ".java", ".js", ".ts", ".html", ".css", ".json"},
    "Programs": {".exe", ".msi", ".msix", ".appx"},
}

DEFAULT_CATEGORY = "Other"


def category_of(file: Path) -> str:
    """Return the category name of a file, based on its extension."""
    extension = file.suffix.lower()
    for name, extensions in CATEGORIES.items():
        if extension in extensions:
            return name
    return DEFAULT_CATEGORY