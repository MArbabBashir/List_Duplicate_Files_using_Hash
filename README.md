
# Duplicate File Finder (Read-Only Hashing CLI)

A read-only Python command-line utility that scans a target directory recursively, groups files by byte size, streams candidate files in chunks to compute SHA-256 hashes, identifies exact duplicates, and calculates reclaimable disk space without modifying or deleting any files.

## Features

* **Read-Only & Non-Destructive:** Scans directories and reports exact duplicates and reclaimable bytes without moving, renaming, or deleting files.
* **Two-Stage Filtering:** Groups files by byte size first (`2+` files per size bucket) and only hashes candidate files that share a file size.
* **Chunked Streaming I/O:** Reads files in fixed `65536`-byte (`64 KB`) binary chunks so memory usage stays steady even on large files.
* **Error Resilience:** Catches `OSError` failures during directory traversal, metadata checks, and file hashing, returning structured error lists instead of crashing.
* **Reclaimable Space Calculation:** Computes total reclaimable bytes across duplicate groups using `(len(paths) - 1) * byte_size` (keeping one copy per identical group).

## Project Structure

```text
.
├── main.py          # Directory traversal (list_files) and end-to-end CLI workflow
├── group_files.py   # Pre-hashing file size grouping (group_by_size)
├── hashing.py       # Chunked binary file hashing (compute_file_hash)
├── duplicates.py    # Exact duplicate grouping and reclaimable space calculation (find_exact_duplicates)
└── README.md

```

## How It Works

1. **Scan (`list_files` in `main.py`):** Validates the root directory with `Path.exists()` and `Path.is_dir()`, recursively collects file paths via `Path.rglob("*")`, and records `(Path, error_message)` tuples on `OSError`.
2. **Group by Size (`group_by_size` in `group_files.py`):** Reads file sizes via `.stat().st_size`, groups paths by byte size, and filters to size buckets containing at least 2 files.
3. **Chunked Hashing (`compute_file_hash` in `hashing.py`):** Opens each candidate file in `"rb"` mode, reads `65536`-byte chunks in a `while` loop, updates a `hashlib.new(algorithm)` state object (defaulting to `"sha256"`), and returns `(hexdigest, error)`.
4. **Find Exact Duplicates & Reclaimable Bytes (`find_exact_duplicates` in `duplicates.py`):** Groups candidate files by `(byte_size, digest)`, filters to groups with `2+` identical files, and sums `(len(paths) - 1) * byte_size` for total reclaimable bytes.

## Usage

1. Activate your virtual environment and ensure `group_files.py`, `hashing.py`, `duplicates.py`, and `main.py` are in the same project directory.
2. Set `usr_path` in `main.py` to the target directory you want to scan (for example, `"G:/Test"`).
3. Run `main.py`:

```bash
python main.py

```

### Sample Output

```text
Program to find duplicate files in Root-Dir using Hashing Algorithm
G:\Test\a.lnk
G:\Test\New Text Document.txt
G:\Test\New folder\New Text Document.txt
G:\Test\Test\New Text Document.txt
G:\Test\Test\test\New Text Document.txt

--- Candidate Size Groups (2+ files) ---
byte_size: 6
  G:\Test\New Text Document.txt
  G:\Test\New folder\New Text Document.txt
  G:\Test\Test\New Text Document.txt
  G:\Test\Test\test\New Text Document.txt

--- Exact Duplicates ---
byte_size: 6, 4bac27393bdd...
  - G:\Test\Test\New Text Document.txt
  - G:\Test\Test\test\New Text Document.txt

Reclaimable space: 6 bytes

```

## Requirements

* Python 3.10+ (uses built-in standard library modules `pathlib` and `hashlib`; no external packages required).