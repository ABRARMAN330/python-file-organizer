# Python File Organizer

A lightweight Python automation script that cleans up cluttered folders (like `Downloads`) by sorting files into categorized subfolders based on file extensions.

## Features
- Uses only built-in Python modules (`pathlib` and `shutil`) — no extra installations needed
- Automatically creates destination folders (`Images`, `Documents`, `Archives`, `Scripts`)
- Defaults to the current folder if you press Enter without typing a path

## How to Use
1. Download `file_organizer.py`.
2. Open your terminal and run:
   ```bash
   python file_organizer.py
   ```
3. Type the folder path you want to organize (or press **Enter** to organize the folder you are currently in).

## Customization
Open `file_organizer.py` and edit the `FILE_CATEGORIES` list at the top to add your own folder names or file types.
