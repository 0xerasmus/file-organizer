#!/usr/bin/env python3
"""
Unit tests for file_organizer.py
"""

import unittest
import tempfile
import os
from pathlib import Path
from file_organizer import get_file_category, load_config, DEFAULT_FILE_TYPES

class TestFileOrganizer(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.test_files = [
            'photo.jpg',
            'document.pdf',
            'spreadsheet.xlsx',
            'video.mp4',
            'audio.mp3',
            'archive.zip',
            'script.py',
            'unknown.xyz'
        ]

        # Create test files
        for filename in self.test_files:
            test_file = Path(self.temp_dir) / filename
            test_file.touch()

    def test_get_file_category(self):
        """Test file categorization."""
        test_cases = [
            ('test.jpg', 'images'),
            ('doc.pdf', 'documents'),
            ('data.xlsx', 'spreadsheets'),
            ('movie.mp4', 'videos'),
            ('song.mp3', 'audio'),
            ('backup.zip', 'archives'),
            ('app.py', 'code'),
            ('unknown.xyz', 'others')
        ]

        for filename, expected_category in test_cases:
            file_path = Path(filename)
            category = get_file_category(file_path, DEFAULT_FILE_TYPES)
            self.assertEqual(category, expected_category,
                           f"File {filename} should be categorized as {expected_category}")

    def test_load_config_default(self):
        """Test loading default configuration when no config file exists."""
        config = load_config('/nonexistent/path/config.json')
        self.assertIn('file_types', config)
        self.assertIn('default_category', config)
        self.assertEqual(config['default_category'], 'others')

    def test_case_insensitive_extensions(self):
        """Test that file extensions are case insensitive."""
        test_cases = [
            ('TEST.JPG', 'images'),
            ('DOC.PDF', 'documents'),
            ('Script.PY', 'code')
        ]

        for filename, expected_category in test_cases:
            file_path = Path(filename)
            category = get_file_category(file_path, DEFAULT_FILE_TYPES)
            self.assertEqual(category, expected_category)

if __name__ == '__main__':
    unittest.main()