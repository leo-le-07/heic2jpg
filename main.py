#!/usr/bin/env python3

import argparse
import sys
from pathlib import Path

from PIL import Image
import pillow_heif

pillow_heif.register_heif_opener()


def is_heic_file(path: Path) -> bool:
    return path.is_file() and path.suffix.lower() in (".heic", ".heif")


def convert_heic_to_jpeg(
    src: Path, quality: int = 95, overwrite: bool = True
) -> bool:
    if not src.exists():
        print(f"Error: {src} does not exist", file=sys.stderr)
        return False

    if not is_heic_file(src):
        return False

    dest = src.with_suffix(".jpg")
    if dest.exists() and not overwrite:
        print(f"Skipping {src}: {dest} already exists", file=sys.stderr)
        return False

    try:
        image = Image.open(src)
        image.save(dest, "JPEG", quality=quality)
        print(f"Converted: {src} -> {dest}")
        return True
    except Exception as e:
        print(f"Error converting {src}: {e}", file=sys.stderr)
        return False


def collect_heic_files(path: Path, recursive: bool = False) -> list[Path]:
    if path.is_file():
        return [path] if is_heic_file(path) else []
    elif path.is_dir():
        files = []
        if recursive:
            files.extend(
                p
                for p in path.rglob("*")
                if is_heic_file(p)
            )
        else:
            files.extend(
                p
                for p in path.iterdir()
                if is_heic_file(p)
            )
        return files
    return []


def process_paths(
    paths: list[Path], recursive: bool = False, quality: int = 95, overwrite: bool = True
) -> int:
    all_files = []
    for path in paths:
        all_files.extend(collect_heic_files(path, recursive))

    if not all_files:
        print("No HEIC files found", file=sys.stderr)
        return 1

    converted = 0
    for file_path in all_files:
        if convert_heic_to_jpeg(file_path, quality, overwrite):
            converted += 1

    return 0 if converted > 0 else 1


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Convert HEIC/HEIF images to JPEG format"
    )
    parser.add_argument(
        "paths",
        nargs="+",
        type=Path,
        help="File or directory paths to process",
    )
    parser.add_argument(
        "-r",
        "--recursive",
        action="store_true",
        help="Recursively process directories",
    )
    parser.add_argument(
        "-q",
        "--quality",
        type=int,
        default=95,
        choices=range(1, 101),
        metavar="1-100",
        help="JPEG quality (1-100, default: 95)",
    )
    parser.add_argument(
        "--no-overwrite",
        action="store_true",
        help="Skip existing JPEG files (default: overwrite)",
    )

    args = parser.parse_args()
    overwrite = not args.no_overwrite

    return process_paths(args.paths, args.recursive, args.quality, overwrite)


if __name__ == "__main__":
    sys.exit(main())
