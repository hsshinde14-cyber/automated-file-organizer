"""Automatically organize files into folders based on their file extensions.

The program previews changes by default. Pass --apply to move files.
"""

from __future__ import annotations

import argparse
import shutil
import sys
from collections import Counter
from pathlib import Path
from typing import Iterable


CATEGORY_EXTENSIONS: dict[str, set[str]] = {
    "Images": {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".svg", ".webp", ".tiff", ".ico", ".heic"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt", ".md", ".tex"},
    "Spreadsheets": {".xls", ".xlsx", ".xlsm", ".csv", ".tsv", ".ods"},
    "Presentations": {".ppt", ".pptx", ".pptm", ".odp", ".key"},
    "Videos": {".mp4", ".mkv", ".mov", ".avi", ".wmv", ".flv", ".webm", ".m4v"},
    "Audio": {".mp3", ".wav", ".aac", ".flac", ".ogg", ".m4a", ".wma", ".opus"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".xz", ".tgz"},
    "Code": {".py", ".java", ".c", ".cpp", ".h", ".hpp", ".js", ".ts", ".jsx", ".tsx", ".html", ".css", ".json", ".xml", ".yml", ".yaml", ".sql", ".sh", ".bat", ".ipynb"},
    "Installers": {".exe", ".msi", ".dmg", ".pkg", ".deb", ".rpm", ".apk"},
    "Fonts": {".ttf", ".otf", ".woff", ".woff2"},
}


def get_category(file_path: Path) -> str:
    """Return the destination folder name for a file."""
    extension = file_path.suffix.lower()
    for category, extensions in CATEGORY_EXTENSIONS.items():
        if extension in extensions:
            return category
    return "Others"


def get_unique_destination(destination: Path) -> Path:
    """Choose a destination that will not overwrite an existing file."""
    if not destination.exists():
        return destination

    counter = 1
    while True:
        candidate = destination.with_name(
            f"{destination.stem} ({counter}){destination.suffix}"
        )
        if not candidate.exists():
            return candidate
        counter += 1


def is_inside(path: Path, directory: Path) -> bool:
    """Check whether path is directory or one of its descendants."""
    try:
        path.resolve().relative_to(directory.resolve())
        return True
    except ValueError:
        return False


def collect_files(source: Path, recursive: bool) -> Iterable[Path]:
    """Collect regular files, excluding the organizer's category folders."""
    category_directories = {source / name for name in [*CATEGORY_EXTENSIONS, "Others"]}
    candidates = source.rglob("*") if recursive else source.iterdir()

    for candidate in candidates:
        if not candidate.is_file() or candidate.is_symlink():
            continue
        if any(is_inside(candidate, folder) for folder in category_directories if folder.exists()):
            continue
        yield candidate


def organize_folder(source: Path, *, recursive: bool = False, apply: bool = False) -> tuple[int, Counter[str]]:
    """Preview or move files into category folders.

    Returns the number of successfully planned/moved files and category counts.
    In preview mode, no files or folders are created.
    """
    source = source.expanduser().resolve()
    if not source.exists():
        raise FileNotFoundError(f"Folder does not exist: {source}")
    if not source.is_dir():
        raise NotADirectoryError(f"Not a folder: {source}")

    files = sorted(collect_files(source, recursive), key=lambda item: str(item).lower())
    counts: Counter[str] = Counter()
    successful = 0

    if not files:
        print("No files found to organize.")
        return 0, counts

    print("PREVIEW MODE — no files will be moved." if not apply else "APPLY MODE — moving files now.")
    print(f"Source folder: {source}\n")

    for file_path in files:
        category = get_category(file_path)
        category_folder = source / category
        destination = get_unique_destination(category_folder / file_path.name)
        display_destination = destination.relative_to(source)

        if apply:
            try:
                category_folder.mkdir(parents=True, exist_ok=True)
                # Re-check the name immediately before moving to avoid overwriting.
                destination = get_unique_destination(category_folder / file_path.name)
                shutil.move(str(file_path), str(destination))
            except (OSError, shutil.Error) as error:
                print(f"[ERROR] Could not move '{file_path}': {error}")
                continue
            print(f"[MOVED] {file_path.relative_to(source)} -> {destination.relative_to(source)}")
        else:
            print(f"[PLAN]  {file_path.relative_to(source)} -> {display_destination}")

        counts[category] += 1
        successful += 1

    print("\nSummary:")
    for category, count in sorted(counts.items()):
        print(f"  {category}: {count}")
    print(f"  Total: {successful}")

    if not apply:
        print("\nNothing has changed. Run again with --apply to move these files.")

    return successful, counts


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Organize files into folders based on file type. Preview is the default."
    )
    parser.add_argument(
        "folder",
        nargs="?",
        default=".",
        help="Folder to organize (default: current folder).",
    )
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Actually move files. Without this flag, the program only previews changes.",
    )
    parser.add_argument(
        "--recursive",
        action="store_true",
        help="Also organize files in subfolders. This moves them into top-level category folders.",
    )
    return parser


def main() -> int:
    args = build_parser().parse_args()
    try:
        organize_folder(Path(args.folder), recursive=args.recursive, apply=args.apply)
        return 0
    except (FileNotFoundError, NotADirectoryError, PermissionError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
