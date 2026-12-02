import unittest
from pathlib import Path

from organizer.categories import DEFAULT_CATEGORY, category_of


class TestCategoryOf(unittest.TestCase):
    def test_image(self):
        self.assertEqual(category_of(Path("photo.jpg")), "Images")

    def test_uppercase_extension(self):
        self.assertEqual(category_of(Path("PHOTO.JPG")), "Images")

    def test_program(self):
        self.assertEqual(category_of(Path("setup.exe")), "Programs")

    def test_archive_with_double_extension(self):
        self.assertEqual(category_of(Path("backup.tar.gz")), "Archives")

    def test_unknown_extension(self):
        self.assertEqual(category_of(Path("file.xyz")), DEFAULT_CATEGORY)

    def test_no_extension(self):
        self.assertEqual(category_of(Path("Makefile")), DEFAULT_CATEGORY)


if __name__ == "__main__":
    unittest.main()