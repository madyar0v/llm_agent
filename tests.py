import unittest

from functions.run_python_file import run_python_file

# from functions.write_file import write_file
# from functions.get_file_content import get_file_content
# from functions.get_files_info import get_files_info

# class TestGetFilesInfo(unittest.TestCase):
#     def test_calculator(self):
#         result = get_files_info("calculator", ".")
#         print(result)
#         expected = """Result for current directory:
#   - main.py: file_size=567 bytes, is_dir=False
#   - tests.py: file_size=1333 bytes, is_dir=False
#   - lorem.txt: file_size=28 bytes, is_dir=False
#   - pkg: file_size=4096 bytes, is_dir=True
# """
#         self.assertEqual(result, expected)
#
#     def test_calculator_pkg(self):
#         result = get_files_info("calculator", "pkg")
#         print(result)
#         expected = """Result for 'pkg' directory:
#   - __pycache__: file_size=4096 bytes, is_dir=True
#   - calculator.py: file_size=1721 bytes, is_dir=False
#   - render.py: file_size=754 bytes, is_dir=False
#   - morelorem.txt: file_size=26 bytes, is_dir=False
# """
#         self.assertEqual(result, expected)
#
#     def test_calculator_bin(self):
#         result = get_files_info("calculator", "/bin")
#         print(result)
#         expected = """Result for '/bin' directory:
#   Error: Cannot list '/bin' as it is outside the permitted working directory"""
#         self.assertEqual(result, expected)
#
#     def test_calculator_back(self):
#         result = get_files_info("calculator", "../")
#         print(result)
#         expected = """Result for '../' directory:
#   Error: Cannot list '../' as it is outside the permitted working directory"""
#         self.assertEqual(result, expected)


# class TestGetFileContent(unittest.TestCase):
# def test_lorem(self):
#     result = get_file_content("calculator", "lorem.txt")
#     result = len(result)
#     expected = 10130
#     self.assertEqual(result, expected)

# def test_main(self):
#     try:
#         result = get_file_content("calculator", "main.py")
#         print(result)
#     except Exception as e:
#         self.fail("test main failed")
#
# def test_pkg_calculator(self):
#     try:
#         result = get_file_content("calculator", "pkg/calculator.py")
#         print(result)
#     except Exception as e:
#         self.fail("test pkg/calculator failed")
#
# def test_bin_cat(self):
#     result = get_file_content("calculator", "/bin/cat")
#     print(result)
#     self.assertRaises(Exception)
#
# def test_pkg_does_not_exist(self):
#     result = get_file_content("calculator", "pgk/pkg_does_not_exist.py")
#     print(result)
#     self.assertRaises(Exception)

# class TestWriteFile(unittest.TestCase):
#     def test_lorem(self):
#         result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
#         print(result)
#
#     def test_pkg_lorem(self):
#         result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
#         print(result)
#
#     def test_tmp(self):
#         result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
#         print(result)


class TestRunPythonFile(unittest.TestCase):
    def test_main(self):
        result = run_python_file("calculator", "main.py")
        print(f"test_main {result}")

    def test_main_arg(self):
        result = run_python_file("calculator", "main.py", ["3 + 5"])
        print(f"test_main_arg {result}")

    def test_tests(self):
        result = run_python_file("calculator", "tests.py")
        print(f"test_tests {result}")

    def test_main_relative(self):
        result = run_python_file("calculator", "../main.py")
        print(f"test_main_relative {result}")

    def test_nonexistant(self):
        result = run_python_file("calculator", "nonexistent.py")
        print(f"test_nonexistant {result}")


if __name__ == "__main__":
    unittest.main()
