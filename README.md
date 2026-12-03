# Python File Organizer
A lightweight Python automation script that cleans up cluttered directories (such as `Downloads`) by sorting files into categorized subfolders based on file extensions.

## Features
- Zero external dependencies (uses Python's built-in `pathlib` and `shutil` modules)
- Automatically creates destination folders (`Images`, `Documents`, `Archives`, `Scripts`)
- Safe fallback to the current working directory if no path is provided

## Usage

1. Clone or download `file_organizer.py`.
2. Run the script in your terminal:
   ```bash
   python file_organizer.py
