#!/usr/bin/env python3
"""
Utility functions for file organizer
"""

import os
import hashlib
from pathlib import Path

def get_file_size_category(file_path):
    """Categorize file by size."""
    size = file_path.stat().st_size

    if size < 1024 * 1024:  # < 1MB
        return "small"
    elif size < 100 * 1024 * 1024:  # < 100MB
        return "medium"
    else:
        return "large"

def get_file_hash(file_path, chunk_size=8192):
    """Calculate MD5 hash of a file."""
    hash_md5 = hashlib.md5()

    try:
        with open(file_path, "rb") as f:
            while chunk := f.read(chunk_size):
                hash_md5.update(chunk)
        return hash_md5.hexdigest()
    except (PermissionError, FileNotFoundError):
        return None

def find_duplicates(directory):
    """Find duplicate files in directory by comparing hashes."""
    directory = Path(directory)
    file_hashes = {}
    duplicates = []

    for file_path in directory.iterdir():
        if file_path.is_file():
            file_hash = get_file_hash(file_path)
            if file_hash:
                if file_hash in file_hashes:
                    duplicates.append((file_path, file_hashes[file_hash]))
                else:
                    file_hashes[file_hash] = file_path

    return duplicates

def format_file_size(size_bytes):
    """Format file size in human readable format."""
    if size_bytes == 0:
        return "0B"

    size_names = ["B", "KB", "MB", "GB", "TB"]
    i = 0
    while size_bytes >= 1024 and i < len(size_names) - 1:
        size_bytes /= 1024.0
        i += 1

    return f"{size_bytes:.1f}{size_names[i]}"

def get_directory_stats(directory):
    """Get statistics about files in directory."""
    directory = Path(directory)
    stats = {
        'total_files': 0,
        'total_size': 0,
        'file_types': {},
        'largest_file': None,
        'smallest_file': None
    }

    for file_path in directory.iterdir():
        if file_path.is_file():
            size = file_path.stat().st_size
            extension = file_path.suffix.lower()

            stats['total_files'] += 1
            stats['total_size'] += size

            if extension in stats['file_types']:
                stats['file_types'][extension] += 1
            else:
                stats['file_types'][extension] = 1

            if stats['largest_file'] is None or size > stats['largest_file'][1]:
                stats['largest_file'] = (file_path.name, size)

            if stats['smallest_file'] is None or size < stats['smallest_file'][1]:
                stats['smallest_file'] = (file_path.name, size)

    return stats