import unittest

from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content

class TestGetInfoFiles(unittest.TestCase):
    def test_dot_dir(self):
        result = get_files_info("calculator", ".")
        # print(result)
        lines = result.splitlines()

        # content-present checks
        self.assertTrue(any("Result for current directory:" in line for line in lines))
        self.assertTrue(any("main.py" in line for line in lines))
        self.assertTrue(any("tests.py" in line for line in lines))
        self.assertTrue(any("pkg" in line and "is_dir=True" in line for line in lines))
    
    def test_pkg_dir(self):
        result = get_files_info("calculator", "pkg")
        # print(result)
        lines = result.splitlines()
    
        self.assertTrue(any("Result for 'pkg' directory:" in line for line in lines))
        self.assertTrue(any("calculator.py" and "is_dir=False" in line for line in lines))
        self.assertTrue(any("render.py" and "is_dir=False" in line for line in lines))
    
    def test_bin_dir(self):
        result = get_files_info("calculator", "/bin")
        # print(result)
        expected = 'Error: Cannot list "/bin" as it is outside the permitted working directory'

        self.assertEqual(result, expected)

    def test_parent_dir(self):
        result = get_files_info("calculator", "../")
        # print(result)
        expected = 'Error: Cannot list "../" as it is outside the permitted working directory'

        self.assertEqual(result, expected)

class TestGetFileContent(unittest.TestCase):
    def test_get_lorem_content(self):
        content = get_file_content("calculator", "lorem.txt")
        trunc = '[...File "lorem.txt" truncated at 10000 characters]'
        

        self.assertLessEqual(len(content), 10061)
        self.assertEqual(content.splitlines()[-1], trunc)

    def test_get_main_content(self):
        content = get_file_content("calculator", "main.py")
        print(content)

        self.assertIn("calculator = Calculator()", content)
    
    def test_get_pkg_content(self):
        content = get_file_content("calculator", "pkg/calculator.py")
        print(content)

        self.assertIn("def _apply_operator(self, operators, values):", content)

    def test_get_bin_content(self):
        content = get_file_content("calculator", "/bin/cat")
        print(content)

        self.assertEqual(content, 'Error: Cannot read "/bin/cat" as it is outside the permitted working directory')
    
    def test_nonexistent_content(self):
        content = get_file_content("calculator", "pkg/does_not_exist.py")
        print(content)

        self.assertEqual(content, 'Error: File not found or is not a regular file: "pkg/does_not_exist.py"')


if __name__ == "__main__":
    unittest.main()