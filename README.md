# File Organizer

A Python command-line tool that automatically organizes files in directories by categorizing them into subdirectories based on file types.

## Features

- **Automatic file categorization** by type (images, documents, videos, audio, etc.)
- **Dry-run mode** for safe preview before actual file operations
- **Configurable file type mappings** via JSON configuration
- **Comprehensive logging** with detailed operation tracking
- **Error handling** for permission issues and file conflicts
- **Duplicate file detection** to avoid overwrites

## Installation

Clone this repository and ensure you have Python 3.6+ installed:

```bash
git clone <repository-url>
cd file-organizer
```

## Usage

### Basic Usage

Preview organization (dry-run mode):
```bash
python file_organizer.py /path/to/directory
```

Actually organize files:
```bash
python file_organizer.py /path/to/directory --execute
```

Enable verbose logging:
```bash
python file_organizer.py /path/to/directory --execute --verbose
```

### File Categories

The tool organizes files into these default categories:
- **images**: jpg, jpeg, png, gif, bmp, svg, webp
- **documents**: pdf, doc, docx, txt, rtf, odt, md
- **spreadsheets**: xls, xlsx, csv, ods
- **presentations**: ppt, pptx, odp
- **videos**: mp4, avi, mkv, mov, wmv, flv, webm
- **audio**: mp3, wav, flac, aac, ogg, wma
- **archives**: zip, rar, 7z, tar, gz, bz2
- **code**: py, js, html, css, cpp, java, go, rs
- **others**: all unrecognized file types

### Configuration

Customize file type mappings by editing `config.json`:

```json
{
  "file_types": {
    "images": [".jpg", ".jpeg", ".png", ".gif"],
    "documents": [".pdf", ".doc", ".docx", ".txt"]
  },
  "default_category": "others"
}
```

## Testing

Run the test suite:
```bash
python test_organizer.py
```

## Requirements

- Python 3.6+
- No external dependencies (uses only standard library)

## Safety

- Always runs in dry-run mode by default
- Creates log files for operation tracking
- Skips files that would cause naming conflicts
- Preserves original file permissions