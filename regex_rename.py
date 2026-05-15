#!/usr/bin/env python3
"""
regex-rename: A CLI tool to batch-rename files using regex patterns.

Features:
- Preview mode (dry run).
- Regex support with capture groups.
- Cross-platform (Python + pathlib).

Usage:
  python3 regex_rename.py --pattern "(.*)\.txt" --replacement "prefix_\1.md" --preview
  python3 regex_rename.py --pattern "(.*)\.txt" --replacement "prefix_\1.md"
"""

import argparse
import re
import sys
from pathlib import Path


def rename_files(directory: str, pattern: str, replacement: str, preview: bool = True) -> None:
    """Rename files in directory using regex pattern and replacement."""
    dir_path = Path(directory)
    if not dir_path.is_dir():
        print(f"Error: {directory} is not a valid directory.", file=sys.stderr)
        sys.exit(1)

    compiled_pattern = re.compile(pattern)
    renamed_count = 0

    for file_path in dir_path.iterdir():
        if not file_path.is_file():
            continue

        new_name = compiled_pattern.sub(replacement, file_path.name)
        if new_name != file_path.name:
            new_path = file_path.with_name(new_name)
            if preview:
                print(f"Preview: {file_path.name} -> {new_name}")
            else:
                file_path.rename(new_path)
                print(f"Renamed: {file_path.name} -> {new_name}")
            renamed_count += 1

    if renamed_count == 0:
        print("No files matched the pattern.")
    elif preview:
        print(f"\nPreview complete. {renamed_count} files would be renamed. Run without --preview to apply changes.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Batch-rename files using regex.")
    parser.add_argument("--directory", default=".", help="Directory containing files to rename (default: current directory)")
    parser.add_argument("--pattern", required=True, help="Regex pattern to match filenames")
    parser.add_argument("--replacement", required=True, help="Replacement string (supports capture groups)")
    parser.add_argument("--preview", action="store_true", help="Preview changes without renaming")
    args = parser.parse_args()

    rename_files(args.directory, args.pattern, args.replacement, args.preview)