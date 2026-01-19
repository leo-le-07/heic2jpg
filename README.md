# HEIC to JPEG Converter

A Python CLI tool that converts HEIC/HEIF image files (iPhone photo format) to JPEG format. The tool supports single files, multiple files, and directories, with optional recursive processing.

## Installation

```bash
uv sync
```

## Usage

### Basic Usage

Convert a single HEIC file:
```bash
uv run main.py photo.heic
```

Convert multiple files:
```bash
uv run main.py photo1.heic photo2.heic photo3.heic
```

Convert all HEIC files in a directory:
```bash
uv run main.py /path/to/photos/
```

Recursively convert all HEIC files in a directory and subdirectories:
```bash
uv run main.py /path/to/photos/ --recursive
```

### Command-Line Options

- `paths` (positional, required): One or more file paths or directory paths to process
- `-r, --recursive`: Recursively process directories
- `-q, --quality QUALITY`: JPEG quality setting (1-100, default: 95)
- `--no-overwrite`: Skip existing JPEG files instead of overwriting them (default: overwrite)

### Examples

Convert with custom quality:
```bash
uv run main.py photo.heic --quality 90
```

Convert without overwriting existing files:
```bash
uv run main.py /path/to/photos/ --no-overwrite
```

Recursive conversion with custom quality:
```bash
uv run main.py /path/to/photos/ --recursive --quality 85
```

## Output

Converted JPEG files are saved in the same location as the original HEIC files, with the `.heic` or `.heif` extension replaced with `.jpg`. The original HEIC files are not modified or deleted.
