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
        """Проверяет сохранение и сортировку результатов по убыванию очков с полными полями."""
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = Path(tmp_dir) / "results.json"
            save_result(120, 1, False, "Игрок", "normal", 3, path)
            save_result(450, 3, True, "Alex", "hard", 5, path)
            loaded = load_results(path)
            self.assertEqual(len(loaded), 2)
            self.assertEqual(loaded[0]["score"], 450)
            self.assertEqual(loaded[0]["status"], "Зачет")
            self.assertEqual(loaded[0]["player_name"], "Alex")
            self.assertEqual(loaded[0]["difficulty"], "hard")
            self.assertEqual(loaded[0]["attempts"], 5)
            self.assertIn("timestamp", loaded[0])

    def test_top10_limit(self) -> None:
        """Проверяет ограничение топа до 10 рекордов."""
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = Path(tmp_dir) / "results.json"
            for i in range(15):
                save_result(i * 10, i + 1, True, "Игрок", "normal", 3, path)
            loaded = load_results(path)
            self.assertEqual(len(loaded), 10)
            self.assertEqual(loaded[0]["score"], 140)  
            

if __name__ == "__main__":
    unittest.main()