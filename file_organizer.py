#!/usr/bin/env python3
"""
File Organizer - Organize files by type and other criteria
"""

import os
import sys
import json
import shutil
import logging
from pathlib import Path
from utils import get_directory_stats, find_duplicates, format_file_size

# Default file type mappings
DEFAULT_FILE_TYPES = {
    'images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp'],
    'documents': ['.pdf', '.doc', '.docx', '.txt', '.rtf', '.odt'],
    'spreadsheets': ['.xls', '.xlsx', '.csv', '.ods'],
    'presentations': ['.ppt', '.pptx', '.odp'],
    'videos': ['.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv', '.webm'],
    'audio': ['.mp3', '.wav', '.flac', '.aac', '.ogg', '.wma'],
    'archives': ['.zip', '.rar', '.7z', '.tar', '.gz', '.bz2'],
    'code': ['.py', '.js', '.html', '.css', '.cpp', '.java', '.go', '.rs']
}

def setup_logging(verbose=False):
    """Setup logging configuration."""
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('file_organizer.log'),
            logging.StreamHandler()
        ]
    )

def load_config(config_path=None):
    """Load configuration from JSON file."""
    if config_path is None:
        config_path = Path(__file__).parent / "config.json"

    try:
        with open(config_path, 'r') as f:
            config = json.load(f)
        logging.info(f"Loaded configuration from {config_path}")
        return config
    except FileNotFoundError:
        logging.warning(f"Config file not found: {config_path}. Using defaults.")
        return {
            "file_types": DEFAULT_FILE_TYPES,
            "default_category": "others"
        }
    except json.JSONDecodeError as e:
        logging.error(f"Error parsing config file: {e}. Using defaults.")
        return {
            "file_types": DEFAULT_FILE_TYPES,
            "default_category": "others"
        }

def get_file_category(file_path, file_types):
    """Determine the category of a file based on its extension."""
    suffix = file_path.suffix.lower()

    for category, extensions in file_types.items():
        if suffix in extensions:
            return category

    return 'others'

def organize_files(target_dir, dry_run=True, config_path=None):
    """Organize files into subdirectories by category."""
    target_dir = Path(target_dir)
    config = load_config(config_path)

    if not target_dir.exists() or not target_dir.is_dir():
        raise ValueError(f"{target_dir} is not a valid directory")

    # Get all files in the directory (excluding subdirectories)
    files = [f for f in target_dir.iterdir() if f.is_file()]

    if not files:
        print("No files found to organize.")
        return

    # Group files by category
    categories = {}
    for file_path in files:
        category = get_file_category(file_path, config['file_types'])
        if category not in categories:
            categories[category] = []
        categories[category].append(file_path)

    # Create directories and move files
    moved_files = 0
    for category, file_list in categories.items():
        category_dir = target_dir / category

        if not dry_run:
            category_dir.mkdir(exist_ok=True)

        print(f"\n{category.upper()} ({len(file_list)} files):")

        for file_path in file_list:
            destination = category_dir / file_path.name

            if dry_run:
                print(f"  Would move: {file_path.name} -> {category}/")
            else:
                try:
                    if destination.exists():
                        logging.warning(f"File already exists: {destination}. Skipping.")
                        print(f"  Skipped: {file_path.name} (already exists)")
                        continue

                    shutil.move(str(file_path), str(destination))
                    print(f"  Moved: {file_path.name} -> {category}/")
                    logging.info(f"Moved {file_path} to {destination}")
                    moved_files += 1
                except PermissionError as e:
                    error_msg = f"Permission denied moving {file_path.name}: {e}"
                    print(f"  Error: {error_msg}")
                    logging.error(error_msg)
                except FileNotFoundError as e:
                    error_msg = f"File not found {file_path.name}: {e}"
                    print(f"  Error: {error_msg}")
                    logging.error(error_msg)
                except Exception as e:
                    error_msg = f"Unexpected error moving {file_path.name}: {e}"
                    print(f"  Error: {error_msg}")
                    logging.error(error_msg)

    if not dry_run:
        print(f"\nSuccessfully organized {moved_files} files.")
        logging.info(f"Organization complete. Moved {moved_files} files.")

def main():
    if len(sys.argv) < 2:
        print("Usage: python file_organizer.py <directory_path> [options]")
        print("Options:")
        print("  --execute: Actually move files (default is dry-run mode)")
        print("  --verbose: Enable verbose logging")
        print("  --stats: Show directory statistics")
        print("  --duplicates: Find and report duplicate files")
        sys.exit(1)

    target_dir = sys.argv[1]
    execute_mode = "--execute" in sys.argv
    verbose_mode = "--verbose" in sys.argv
    stats_mode = "--stats" in sys.argv
    duplicates_mode = "--duplicates" in sys.argv

    setup_logging(verbose_mode)

    try:
        target_path = Path(target_dir)

        if stats_mode:
            print(f"Directory Statistics for: {target_dir}")
            stats = get_directory_stats(target_path)
            print(f"Total files: {stats['total_files']}")
            print(f"Total size: {format_file_size(stats['total_size'])}")

            if stats['largest_file']:
                print(f"Largest file: {stats['largest_file'][0]} ({format_file_size(stats['largest_file'][1])})")
            if stats['smallest_file']:
                print(f"Smallest file: {stats['smallest_file'][0]} ({format_file_size(stats['smallest_file'][1])})")

            print("\nFile types:")
            for ext, count in sorted(stats['file_types'].items()):
                print(f"  {ext or 'no extension'}: {count} files")
            return

        if duplicates_mode:
            print(f"Searching for duplicates in: {target_dir}")
            duplicates = find_duplicates(target_path)

            if duplicates:
                print(f"Found {len(duplicates)} duplicate pairs:")
                for i, (file1, file2) in enumerate(duplicates, 1):
                    print(f"  {i}. {file1.name} <-> {file2.name}")
            else:
                print("No duplicates found.")
            return

        logging.info(f"Starting file organization in: {target_dir}")
        print(f"Organizing files in: {target_dir}")

        if not execute_mode:
            print("Running in DRY-RUN mode. Use --execute to actually move files.")
            logging.info("Running in dry-run mode")

        organize_files(target_dir, dry_run=not execute_mode)

    except ValueError as e:
        error_msg = f"Invalid directory: {e}"
        print(f"Error: {error_msg}")
        logging.error(error_msg)
        sys.exit(1)
    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
        logging.info("Operation cancelled by user")
        sys.exit(0)
    except Exception as e:
        error_msg = f"Unexpected error: {e}"
        print(f"Error: {error_msg}")
        logging.critical(error_msg, exc_info=True)
        sys.exit(1)

if __name__ == "__main__":
    main()