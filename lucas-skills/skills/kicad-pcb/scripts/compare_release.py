#!/usr/bin/env python3
"""Compare a staged fabrication directory with a ZIP, without extracting files."""

import argparse
import os
from pathlib import Path
import stat
import sys
import zipfile
import zlib


def name_key(name):
    parts = name.split("/")
    if (not name or "\\" in name or ":" in name or
            any(part in {"", ".", ".."} for part in parts) or
            any(ord(ch) < 32 for ch in name)):
        raise ValueError(f"Ambiguous release path {name!r}")
    return name.casefold()


def staged_files(folder, prefix):
    """Read all regular files in the selected folder, preserving relative paths."""
    files = {}
    seen = set()

    def visit(directory):
        with os.scandir(directory) as entries:
            for entry in entries:
                path = Path(entry.path)
                if entry.is_symlink():
                    raise ValueError(f"Linked entry in staging folder: {path}")
                if entry.is_dir(follow_symlinks=False):
                    visit(path)
                elif entry.is_file(follow_symlinks=False):
                    name = prefix + path.relative_to(folder).as_posix()
                    key = name_key(name)
                    if key in seen:
                        raise ValueError(f"Ambiguous staged filename: {name}")
                    seen.add(key)
                    files[name] = path
                else:
                    raise ValueError(f"Expected a regular file: {path}")

    visit(folder)
    if not files:
        raise ValueError("The staging folder contains no files")
    return files


def archive_files(archive):
    files = {}
    seen = set()
    for item in archive.infolist():
        if item.orig_filename != item.filename:
            raise ValueError(f"Ambiguous ZIP entry {item.orig_filename!r}")
        name = item.filename[:-1] if item.is_dir() else item.filename
        key = name_key(name)
        if key in seen:
            raise ValueError(f"Duplicate or case-ambiguous ZIP entry: {name}")
        seen.add(key)
        kind = stat.S_IFMT(item.external_attr >> 16) if item.create_system == 3 else 0
        expected_kind = stat.S_IFDIR if item.is_dir() else stat.S_IFREG
        if kind and kind != expected_kind:
            raise ValueError(f"Unexpected ZIP entry type: {name}")
        if item.flag_bits & 1:
            raise ValueError(f"Encrypted ZIP entry: {name}")
        if not item.is_dir():
            files[name] = item
    return files


def same_bytes(path, archive, item):
    if path.stat().st_size != item.file_size:
        return False
    with path.open("rb") as original, archive.open(item) as packed:
        while True:
            block = original.read(65536)
            if block != packed.read(65536):
                return False
            if not block:
                return True


def compare(folder, archive_path, prefix):
    if folder.is_symlink() or not folder.is_dir():
        raise ValueError("Select a regular staging directory")
    if archive_path.is_symlink() or not archive_path.is_file():
        raise ValueError("Select an existing ZIP file")
    if folder.resolve() in archive_path.resolve().parents:
        raise ValueError("Keep the ZIP outside the staging directory")
    if prefix:
        prefix = prefix[:-1] if prefix.endswith("/") else prefix
        name_key(prefix)
        prefix += "/"
    staged = staged_files(folder, prefix)
    with zipfile.ZipFile(archive_path) as archive:
        packed = archive_files(archive)
        missing = staged.keys() - packed.keys()
        extra = packed.keys() - staged.keys()
        changed = [name for name in staged.keys() & packed.keys()
                   if not same_bytes(staged[name], archive, packed[name])]
    for label, names in (("Missing from ZIP", missing), ("Extra in ZIP", extra),
                         ("Different contents", changed)):
        for name in sorted(names):
            print(f"{label}: {name}")
    print(f"Staged {len(staged)} | ZIP {len(packed)} | Missing {len(missing)} | "
          f"Extra {len(extra)} | Different {len(changed)}")
    print("This comparison checks file names and bytes only. Verify the board revision and plots separately.")
    return 1 if missing or extra or changed else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Directory of staged release files")
    parser.add_argument("archive", type=Path, help="ZIP outside the staging directory")
    parser.add_argument("--prefix", default="", help="Expected parent folder within the ZIP")
    args = parser.parse_args()
    try:
        return compare(args.folder, args.archive, args.prefix)
    except (OSError, ValueError, RuntimeError, EOFError, zipfile.BadZipFile, zlib.error) as exc:
        print(f"Comparison incomplete: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
