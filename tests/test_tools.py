import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from agent import tools

class ToolTests(unittest.TestCase):
    def test_calculator(self):
        self.assertEqual(tools.calculate("2 + 3 * 4"), "14")

    def test_calculator_rejects_code(self):
        with self.assertRaises(ValueError):
            tools.calculate("__import__('os').system('echo unsafe')")

    def test_current_time(self):
        value = tools.current_time("Asia/Kolkata")
        self.assertIn("+05:30", value)

    def test_write_requires_permission(self):
        with self.assertRaises(PermissionError):
            tools.write_file("test.txt", "hello", allow_write=False)

    def test_path_traversal_blocked(self):
        with self.assertRaises(ValueError):
            tools._safe_path("../../outside.txt")

    def test_write_and_read_inside_workspace(self):
        with tempfile.TemporaryDirectory() as tmp:
            temp_root = Path(tmp).resolve()
            with patch.object(tools, "ROOT", temp_root):
                tools.write_file("nested/hello.txt", "hello", allow_write=True)
                self.assertEqual(tools.read_file("nested/hello.txt"), "hello")

if __name__ == "__main__":
    unittest.main()
