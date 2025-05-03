#!/usr/bin/env python3
"""
File Organizer - Organize files by type and other criteria
"""

import os
import sys
import json
import shutil
from pathlib import Path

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

def load_config(config_path=None):
    """Load configuration from JSON file."""
    if config_path is None:
        config_path = Path(__file__).parent / "config.json"

    try:
        with open(config_path, 'r') as f:
            config = json.load(f)
        return config
    except FileNotFoundError:
        print(f"Config file not found: {config_path}. Using defaults.")
        return {
            "file_types": DEFAULT_FILE_TYPES,
            "default_category": "others"
        }
    except json.JSONDecodeError as e:
        print(f"Error parsing config file: {e}. Using defaults.")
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
                    shutil.move(str(file_path), str(destination))
                    print(f"  Moved: {file_path.name} -> {category}/")
                    moved_files += 1
                except Exception as e:
                    print(f"  Error moving {file_path.name}: {e}")

    if not dry_run:
        print(f"\nSuccessfully organized {moved_files} files.")

def main():
    if len(sys.argv) < 2:
        print("Usage: python file_organizer.py <directory_path> [--execute]")
        print("  --execute: Actually move files (default is dry-run mode)")
        sys.exit(1)

    target_dir = sys.argv[1]
    execute_mode = "--execute" in sys.argv

    try:
        print(f"Organizing files in: {target_dir}")
        if not execute_mode:
            print("Running in DRY-RUN mode. Use --execute to actually move files.")

        organize_files(target_dir, dry_run=not execute_mode)

    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()