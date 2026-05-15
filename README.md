# regex-rename

A CLI tool to batch-rename files using regex patterns. Cross-platform, lightweight, and open-source.

![GitHub License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python Version](https://img.shields.io/badge/python-3.6+-green.svg)

## Features
- **Preview mode**: Dry run to see changes before applying.
- **Regex support**: Use capture groups for flexible renaming.
- **Cross-platform**: Works on Linux, macOS, and Windows.

## Installation
```bash
pip install regex-rename  # Coming soon to PyPI
# OR
git clone https://github.com/femirins/regex-rename.git
cd regex-rename
```

## Usage
### Basic Example
Rename all `.txt` files to `.md` with a prefix:
```bash
python3 regex_rename.py --pattern "(.*)\.txt" --replacement "prefix_\1.md" --directory /path/to/files
```

### Preview Mode (Dry Run)
```bash
python3 regex_rename.py --pattern "(.*)\.txt" --replacement "prefix_\1.md" --directory /path/to/files --preview
```

### Regex Capture Groups
Rename files like `2023-01-01_notes.txt` to `notes_2023-01-01.md`:
```bash
python3 regex_rename.py --pattern "(\d{4}-\d{2}-\d{2})_(.*)\.txt" --replacement "\2_\1.md" --directory /path/to/files
```

## Technical Architecture
- **Language**: Python 3.6+
- **Dependencies**: `pathlib` (built-in), `argparse` (built-in), `re` (built-in).
- **Cross-Platform**: Uses `pathlib.Path` for filesystem operations.

## Why This Tool?
Existing tools like `rename` (Linux) or PowerShell scripts are:
- **Unintuitive**: Require complex regex syntax.
- **Not cross-platform**: Windows/Linux/macOS have different tools.
- **No preview mode**: Risk of accidental renames.

`regex-rename` solves these problems with a simple, unified CLI.

## License
MIT. See [LICENSE](LICENSE) for details.