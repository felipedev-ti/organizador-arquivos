# File Organizer

[![Tests](https://github.com/felipedev-ti/organizador-arquivos/actions/workflows/tests.yml/badge.svg)](https://github.com/felipedev-ti/organizador-arquivos/actions/workflows/tests.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/github/license/felipedev-ti/organizador-arquivos)](LICENSE)
[![Release](https://img.shields.io/github/v/release/felipedev-ti/organizador-arquivos)](https://github.com/felipedev-ti/organizador-arquivos/releases)

🇧🇷 [Leia em português](README.pt-BR.md)

A command-line tool that organizes the files of a folder (such as Downloads) into subfolders by category. Written in **pure Python**, using only the standard library, with no external dependencies.

## Why it is safe

- **Dry run by default:** without `--execute`, it only shows what it would do and moves nothing.
- **Never overwrites:** if `photo.jpg` already exists at the destination, the new file becomes `photo (1).jpg`.
- **Leaves alone** subfolders, hidden files, temporary files (`.crdownload`, `.part`, `.tmp`) and system files.

## Requirements

- Python 3.10 or newer
- No packages to install

## Usage

Clone the repository and, from the project folder, tell Python where the code is:

```powershell
# Windows (PowerShell)
$env:PYTHONPATH = "src"
python -m organizer "$env:USERPROFILE\Downloads"
```

```bash
# Linux / macOS
PYTHONPATH=src python3 -m organizer ~/Downloads
```

### Options

| Option | What it does |
|---|---|
| `folder` | Folder to organize (required) |
| `--execute` | Actually moves the files (without it, only simulates) |
| `--by-date` | Creates `year/month` subfolders inside each category |
| `--version` | Shows the version |

### Example output

```
Mode: DRY RUN (nothing will be moved)
Folder: C:\Users\you\Downloads

  photo.jpg  ->  Images\photo.jpg
  report.pdf  ->  Documents\report.pdf
  setup.exe  ->  Programs\setup.exe
  backup.zip  ->  Archives\backup.zip

Summary:
  Archives     1
  Documents    1
  Images       1
  Programs     1
  Total        4

Use --execute to apply.
```

To apply for real:

```powershell
python -m organizer "$env:USERPROFILE\Downloads" --execute
```

## Categories

| Category | Extensions |
|---|---|
| Images | jpg, jpeg, png, gif, bmp, webp, svg |
| Documents | pdf, doc, docx, txt, odt, xls, xlsx, ppt, pptx, csv |
| Videos | mp4, mkv, avi, mov, wmv |
| Audio | mp3, wav, flac, ogg, m4a |
| Archives | zip, rar, 7z, tar, gz |
| Code | py, c, cpp, h, java, js, ts, html, css, json |
| Programs | exe, msi, msix, appx |
| Other | any other extension |

## How the code is organized

```
src/organizer/
├── categories.py    # extension -> category
├── organizer.py     # plan, execute and summarize the moves
├── cli.py           # arguments and terminal output
└── __main__.py      # allows python -m organizer
tests/               # tests with unittest
```

**Design decision:** the program separates *planning* from *executing*. `plan()` only reads the disk and returns a list of immutable moves (`dataclass(frozen=True)`); only `execute()` changes files. This is what makes the dry run trustworthy: the plan shown is exactly the plan applied.

## Tests

```powershell
$env:PYTHONPATH = "src"
python -m unittest discover -s tests -v
```

The tests use temporary folders and never touch your real files.

## Standard library modules used

`pathlib`, `shutil`, `argparse`, `dataclasses`, `collections`, `datetime`, `unittest`, `tempfile`

## Roadmap

- [x] Code, CLI messages and documentation in English
- [ ] Move history and `--undo`
- [ ] Customizable categories through a JSON file
- [ ] Option to organize subfolders recursively

## License

MIT. See the [LICENSE](LICENSE) file.