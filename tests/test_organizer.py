import os
import tempfile
import unittest
from datetime import datetime
from pathlib import Path

from organizer.organizer import _free_destination, execute, plan, summarize


class TestOrganizer(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.folder = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def _create(self, *names):
        for name in names:
            (self.folder / name).write_text("x")

    def test_plan_does_not_change_the_disk(self):
        self._create("photo.jpg")
        plan(self.folder)
        self.assertTrue((self.folder / "photo.jpg").exists())
        self.assertFalse((self.folder / "Images").exists())

    def test_execute_moves_the_files(self):
        self._create("photo.jpg", "report.pdf")
        execute(plan(self.folder))
        self.assertTrue((self.folder / "Images" / "photo.jpg").exists())
        self.assertTrue((self.folder / "Documents" / "report.pdf").exists())
        self.assertFalse((self.folder / "photo.jpg").exists())

    def test_does_not_overwrite_existing_file(self):
        (self.folder / "Images").mkdir()
        (self.folder / "Images" / "photo.jpg").write_text("old")
        self._create("photo.jpg")

        moves = plan(self.folder)
        self.assertEqual(moves[0].destination.name, "photo (1).jpg")

        execute(moves)
        self.assertEqual((self.folder / "Images" / "photo.jpg").read_text(), "old")
        self.assertTrue((self.folder / "Images" / "photo (1).jpg").exists())

    def test_free_destination_respects_reserved(self):
        destination = self.folder / "a.txt"
        free = _free_destination(destination, {destination})
        self.assertEqual(free.name, "a (1).txt")

    def test_ignores_hidden_temporary_and_system_files(self):
        self._create(".hidden", "video.mp4.crdownload", "desktop.ini", "ok.txt")
        names = [m.source.name for m in plan(self.folder)]
        self.assertEqual(names, ["ok.txt"])

    def test_ignores_subfolders(self):
        (self.folder / "sub").mkdir()
        self.assertEqual(plan(self.folder), [])

    def test_by_date_creates_year_month_subfolders(self):
        self._create("photo.jpg")
        when = datetime(2025, 3, 15, 12).timestamp()
        os.utime(self.folder / "photo.jpg", (when, when))

        moves = plan(self.folder, by_date=True)
        expected = self.folder / "Images" / "2025" / "03" / "photo.jpg"
        self.assertEqual(moves[0].destination, expected)

    def test_summarize_counts_by_category(self):
        self._create("a.jpg", "b.png", "c.pdf")
        counts = summarize(plan(self.folder))
        self.assertEqual(counts, {"Images": 2, "Documents": 1})


if __name__ == "__main__":
    unittest.main()