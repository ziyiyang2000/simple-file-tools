# Simple File Tools

[![CI](https://github.com/ziyiyang2000/simple-file-tools/actions/workflows/ci.yml/badge.svg)](https://github.com/ziyiyang2000/simple-file-tools/actions/workflows/ci.yml)

A small set of Python scripts for everyday file operations. No third-party dependencies.

## Tools

### Batch rename (`rename_files.py`)

Add a prefix to every file in a directory.

```bash
python rename_files.py /path/to/folder prefix_
python rename_files.py /path/to/folder prefix_ --dry-run
```

Files stay in place; only their names change (for example, `notes.txt` becomes `prefix_notes.txt`).

- Files that already start with the prefix are left unchanged, so running the command twice does not produce `prefix_prefix_notes.txt`.
- Existing destination names are never overwritten. A numeric suffix is added instead (`prefix_notes-1.txt`).
- `--dry-run` previews the renames without changing files.
- Dotfiles are skipped unless `--include-hidden` is passed.
- A missing directory, or a prefix that contains a path separator, exits with status 1.

## Requirements

- Python 3.6+

## Tests

```bash
pip install pytest
pytest
```

## License

[MIT](LICENSE)
