#!/usr/bin/env python3
"""
File Organizer - Organize files by type and other criteria
"""

import os
import sys
from pathlib import Path

# File type mappings
FILE_TYPES = {
    'images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp'],
    'documents': ['.pdf', '.doc', '.docx', '.txt', '.rtf', '.odt'],
    'spreadsheets': ['.xls', '.xlsx', '.csv', '.ods'],
    'presentations': ['.ppt', '.pptx', '.odp'],
    'videos': ['.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv', '.webm'],
    'audio': ['.mp3', '.wav', '.flac', '.aac', '.ogg', '.wma'],
    'archives': ['.zip', '.rar', '.7z', '.tar', '.gz', '.bz2'],
    'code': ['.py', '.js', '.html', '.css', '.cpp', '.java', '.go', '.rs']
}

def get_file_category(file_path):
    """Determine the category of a file based on its extension."""
    suffix = file_path.suffix.lower()

    for category, extensions in FILE_TYPES.items():
        if suffix in extensions:
            return category

    return 'others'

def main():
    if len(sys.argv) != 2:
        print("Usage: python file_organizer.py <directory_path>")
        sys.exit(1)

    target_dir = Path(sys.argv[1])

    if not target_dir.exists() or not target_dir.is_dir():
        print(f"Error: {target_dir} is not a valid directory")
        sys.exit(1)

    print(f"Organizing files in: {target_dir}")

    # Get all files in the directory
    files = [f for f in target_dir.iterdir() if f.is_file()]

    if not files:
        print("No files found to organize.")
        return

    # Group files by category
    categories = {}
    for file_path in files:
        category = get_file_category(file_path)
        if category not in categories:
            categories[category] = []
        categories[category].append(file_path)

    # Display organization plan
    print("\nFiles will be organized as follows:")
    for category, file_list in categories.items():
        print(f"\n{category.upper()} ({len(file_list)} files):")
        for file_path in file_list[:5]:  # Show first 5 files
            print(f"  - {file_path.name}")
        if len(file_list) > 5:
            print(f"  ... and {len(file_list) - 5} more files")

if __name__ == "__main__":
    main()