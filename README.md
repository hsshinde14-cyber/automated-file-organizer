# Automated File Organizer

**CODTECH Internship — Task 1**

> **Candidate Name:** Harshwardhan Shinde  
> **Intern ID:** `CITS9567`  
> **Organization:** CODTECH IT Solutions Private Limited  
> **Internship Program:** Python Programming  
> **Duration:** 4 Weeks  
> **Internship Period:** 08 October 2026 – 05 November 2026

## Project overview

Automated File Organizer is a Python command-line application that sorts files into folders based on their extensions. It helps keep a downloads folder or another directory neat and easier to navigate.

The application supports a preview mode, optional recursive organization, collision-safe file moves, and a summary of the files handled.

## Features

- Sorts images, documents, spreadsheets, presentations, videos, audio, archives, code, installers, and fonts into separate folders.
- Places unrecognized file types in an `Others` folder.
- Preview mode is the default; files are not moved unless `--apply` is supplied.
- Avoids overwriting files by adding a number to duplicate filenames, such as `photo (1).jpg`.
- Can include files inside subfolders with `--recursive`.
- Uses only Python's standard library. No third-party packages are required.

## Folder structure

```text
automated-file-organizer/
├── organizer.py
├── README.md
├── .gitignore
└── tests/
    └── test_organizer.py
```

## Requirements

- Python 3.9 or newer
- Windows, macOS, or Linux

## How to run

Open a terminal in the project folder.

### 1. Preview the organization (safe default)

```bash
python organizer.py "C:/Users/YourName/Downloads"
```

This displays where each file would go without changing anything.

### 2. Move the files

After checking the preview, run:

```bash
python organizer.py "C:/Users/YourName/Downloads" --apply
```

Replace the example path with the folder you actually want to organize. Do not test on important files first; use a temporary test folder or a backup.

### 3. Include subfolders (optional)

```bash
python organizer.py "C:/Users/YourName/Downloads" --recursive
```

To actually move those files, add `--apply`:

```bash
python organizer.py "C:/Users/YourName/Downloads" --recursive --apply
```

When recursive mode is enabled, files from nested folders are moved into the top-level category folders. The original subfolder structure is not preserved.

## Categories

| Folder | Example file types |
|---|---|
| Images | PNG, JPG, JPEG, GIF, SVG, WEBP |
| Documents | PDF, DOCX, TXT, RTF, MD |
| Spreadsheets | XLSX, XLS, CSV, TSV |
| Presentations | PPTX, PPT, ODP |
| Videos | MP4, MKV, MOV, AVI |
| Audio | MP3, WAV, AAC, FLAC |
| Archives | ZIP, RAR, 7Z, TAR, GZ |
| Code | PY, JAVA, C, CPP, JS, HTML, CSS, JSON, SQL |
| Installers | EXE, MSI, DMG, APK, DEB |
| Fonts | TTF, OTF, WOFF, WOFF2 |
| Others | File types not listed above |

## Run the tests

From the project folder, run:

```bash
python -m unittest discover -s tests -v
```

## How it works

1. The program reads the files in the selected folder.
2. It checks each file's extension and selects a category.
3. It creates a destination path inside the selected folder.
4. It checks for an existing filename and chooses a non-conflicting name if needed.
5. In preview mode, it prints the planned moves. With `--apply`, it creates category folders and moves the files.
6. It prints a summary by category.

## Safety notes

- Preview mode is the default. Add `--apply` only after reviewing the planned moves.
- The program does not intentionally overwrite an existing file.
- Moving files changes their locations. Keep a backup of important data.
- Recursive mode flattens nested files into category folders; it does not retain their original directory paths.

## Technologies used

- Python
- `pathlib` for file and directory paths
- `shutil` for moving files
- `argparse` for command-line arguments
- `unittest` for automated tests

## Internship submission checklist

- [x] Add the CODTECH InternID and internship details to this README.
- [ ] Run the program in preview mode on a test folder.
- [ ] Run the unit tests and confirm they pass.
- [ ] Push this project to your GitHub account.
- [ ] Submit the public GitHub repository URL in the CODTECH internship portal.
