# Design Document: regex-rename

## 1. Problem Statement
Users frequently need to batch-rename files using regex patterns, but existing tools are:
- **Unintuitive**: Require complex syntax (e.g., `rename` on Linux).
- **Not cross-platform**: Windows/Linux/macOS have different tools.
- **Risky**: No preview mode, leading to accidental renames.

## 2. Solution
`regex-rename` is a CLI tool that:
- Uses **Python’s `re` module** for regex support.
- Provides a **preview mode** for safety.
- Works **cross-platform** via `pathlib`.

## 3. Technical Design
### 3.1. Core Logic
```python
def rename_files(directory: str, pattern: str, replacement: str, preview: bool) -> None:
    dir_path = Path(directory)
    compiled_pattern = re.compile(pattern)
    for file_path in dir_path.iterdir():
        if not file_path.is_file():
            continue
        new_name = compiled_pattern.sub(replacement, file_path.name)
        if new_name != file_path.name:
            if preview:
                print(f"Preview: {file_path.name} -> {new_name}")
            else:
                file_path.rename(file_path.with_name(new_name))
```

### 3.2. Error Handling
- **Invalid directory**: Exits with error message.
- **No matches**: Informs user no files matched the pattern.

### 3.3. Dependencies
- **Python 3.6+**: Uses `pathlib` and f-strings.
- **No external dependencies**: Pure Python.

## 4. Testing
### 4.1. Test Cases
| Test Case                     | Expected Outcome                          |
|-------------------------------|-------------------------------------------|
| Rename `.txt` to `.md`        | Files renamed, non-matches untouched.     |
| Preview mode                  | Prints changes without renaming.          |
| Invalid directory             | Error message, exit code 1.               |
| No matches                    | "No files matched the pattern."          |

### 4.2. Reproducible Tutorial
1. Create test files:
   ```bash
   mkdir test_files && cd test_files
   touch file1.txt file2.txt document.pdf
   ```
2. Run preview:
   ```bash
   python3 regex_rename.py --pattern "(.*)\.txt" --replacement "renamed_\1.md" --preview
   ```
3. Apply changes:
   ```bash
   python3 regex_rename.py --pattern "(.*)\.txt" --replacement "renamed_\1.md"
   ```

## 5. Future Work
- **PyPI Package**: Publish for `pip install regex-rename`.
- **GUI Wrapper**: For non-technical users.
- **Undo Feature**: Track changes for rollback.

## 6. License
MIT. Free for commercial and personal use.