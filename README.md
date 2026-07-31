# archive-index

A CLI tool that lists the contents of a ZIP archive with file sizes, member count, and total size.

Requires Python 3.11 or later.

## Usage

```bash
python archive_index.py path/to/archive.zip
python archive_index.py path/to/archive.zip --format json
```

Output (text format):
```
2 a
2 b
```

Output (JSON format):
```json
{
  "members": [
    {"name": "a", "size": 1},
    {"name": "b", "size": 2}
  ],
  "count": 2,
  "total_size": 3
}
```

## Exit Codes

- **0** — success
- **2** — cannot read archive (not found, corrupted, not a ZIP)
