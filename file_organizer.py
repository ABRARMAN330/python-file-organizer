import os
import shutil
from pathlib import Path

# Map folder names to file extensions
FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".svg", ".webp"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".csv", ".md"],
    "Archives": [".zip", ".rar", ".tar", ".gz"],
    "Scripts": [".py", ".js", ".html", ".css", ".json"],
}

def organize_folder(target_dir: str) -> None:
    folder = Path(target_dir)
    if not folder.exists():
        print(f"Error: '{target_dir}' does not exist.")
        return

    moved_count = 0

    for item in folder.iterdir():
        if item.is_file():
            ext = item.suffix.lower()
            for category, extensions in FILE_CATEGORIES.items():
                if ext in extensions:
                    dest_folder = folder / category
                    dest_folder.mkdir(exist_ok=True)
                    shutil.move(str(item), str(dest_folder / item.name))
                    print(f"Moved: {item.name} -> {category}/")
                    moved_count += 1
                    break

    print(f"\nDone! Organized {moved_count} files.")

if __name__ == "__main__":
    # Change this path to any folder you want to test on
    target = input("Enter folder path to organize (or press Enter for current folder): ").strip()
    organize_folder(target or ".")
