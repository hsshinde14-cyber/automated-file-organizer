import tempfile
import unittest
from pathlib import Path

from organizer import get_category, get_unique_destination, organize_folder


class FileOrganizerTests(unittest.TestCase):
    def test_get_category(self):
        self.assertEqual(get_category(Path("photo.JPG")), "Images")
        self.assertEqual(get_category(Path("notes.pdf")), "Documents")
        self.assertEqual(get_category(Path("data.csv")), "Spreadsheets")
        self.assertEqual(get_category(Path("unknown.xyz")), "Others")

    def test_unique_destination_does_not_overwrite(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            folder = Path(temp_dir)
            (folder / "report.txt").write_text("first", encoding="utf-8")
            (folder / "report (1).txt").write_text("second", encoding="utf-8")
            result = get_unique_destination(folder / "report.txt")
            self.assertEqual(result.name, "report (2).txt")

    def test_preview_does_not_move_files(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            folder = Path(temp_dir)
            original = folder / "photo.jpg"
            original.write_bytes(b"image")
            count, categories = organize_folder(folder, apply=False)
            self.assertEqual(count, 1)
            self.assertEqual(categories["Images"], 1)
            self.assertTrue(original.exists())
            self.assertFalse((folder / "Images").exists())

    def test_apply_moves_files_into_categories(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            folder = Path(temp_dir)
            original = folder / "notes.txt"
            original.write_text("hello", encoding="utf-8")
            count, categories = organize_folder(folder, apply=True)
            self.assertEqual(count, 1)
            self.assertEqual(categories["Documents"], 1)
            self.assertFalse(original.exists())
            self.assertEqual((folder / "Documents" / "notes.txt").read_text(encoding="utf-8"), "hello")

    def test_existing_same_name_is_not_overwritten(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            folder = Path(temp_dir)
            source = folder / "photo.jpg"
            source.write_bytes(b"new")
            images = folder / "Images"
            images.mkdir()
            (images / "photo.jpg").write_bytes(b"old")
            organize_folder(folder, apply=True)
            self.assertEqual((images / "photo.jpg").read_bytes(), b"old")
            self.assertEqual((images / "photo (1).jpg").read_bytes(), b"new")


if __name__ == "__main__":
    unittest.main()
