import unittest
from functions.get_files_info import get_files_info


class TestGetFilesInfo(unittest.TestCase):
    def test_get_files_info_valid_directory(self):
        expected = """- main.py: file_size=600 bytes, is_dir=False
- pkg: file_size=4096 bytes, is_dir=True
- tests.py: file_size=1390 bytes, is_dir=False"""
        result = get_files_info("calculator", ".") # Here the output string will come
        self.assertIn(expected, result)

    def test_get_files_info_valid_directory1(self):
        expected = """- calculator.py: file_size=1797 bytes, is_dir=False
- render.py: file_size=788 bytes, is_dir=False
- __pycache__: file_size=4096 bytes, is_dir=True"""
        result = get_files_info("calculator", "pkg")
        self.assertIn(expected, result)

    def test_get_files_info_invalid_directory(self):
        excepted = 'Error: Cannot list "/bin" as it is outside the permitted working directory'
        result = get_files_info("calculator", "/bin")
        self.assertIn(excepted, result)

    def test_get_files_info_invalid_directory1(self):
        excepted = 'Error: Cannot list "../" as it is outside the permitted working directory'
        result = get_files_info("calculator", "../")
        self.assertIn(excepted, result)


if __name__ == "__main__":
    unittest.main()
    print(get_files_info("calculator", "."))