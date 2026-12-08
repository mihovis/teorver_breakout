"""Тесты сохранения и загрузки результатов в JSON."""

import tempfile
import unittest
from pathlib import Path

from game.storage import load_results, save_result

class TestStorage(unittest.TestCase):
    """Проверяет чтение и запись таблицы рекордов в results.json."""

    def test_missing_or_corrupted_file(self) -> None:
        """Проверяет безопасную обработку отсутствующего и битого JSON-файла."""
        with tempfile.TemporaryDirectory() as tmp_dir:
            self.assertEqual(load_results(Path(tmp_dir) / "missing.json"), [])
            broken = Path(tmp_dir) / "broken.json"
            broken.write_text("{bad", encoding="utf-8")
            self.assertEqual(load_results(broken), [])

    def test_save_and_sort(self) -> None:
        """Проверяет сохранение и сортировку результатов по убыванию очков."""
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = Path(tmp_dir) / "results.json"
            save_result(120, 1, False, path)
            save_result(450, 3, True, path)
            loaded = load_results(path)
            self.assertEqual(len(loaded), 2)
            self.assertEqual(loaded[0]["score"], 450)
            self.assertEqual(loaded[0]["status"], "Зачет")


if __name__ == "__main__":
    unittest.main()