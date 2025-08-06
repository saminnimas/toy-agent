from functions.get_files_info import get_files_info
from functions.get_files_content import get_file_content
from functions.write_files import write_file
from functions.run_python import run_python_file


def test_file_info():
    print("Result for current directory:")
    result1 = get_files_info("calculator", ".")
    print(result1)


    print("Result for 'pkg' directory:")
    result2 = get_files_info("calculator", "pkg")
    print(result2)


    print("Result for '/bin' directory:")
    result3 = get_files_info("calculator", "/bin")
    print(result3)


    print("Result for '../' directory:")
    result4 = get_files_info("calculator", "../")
    print(result4)


def test_file_content():
    # print(get_file_content("calculator", "lorem.txt"))
    print(get_file_content("calculator", "main.py"))
    print(get_file_content("calculator", "pkg/calculator.py"))
    print(get_file_content("calculator", "/bin/cat"))


def test_write():
    result = write_file("calculator", "test.txt", "wait, this isn't lorem ipsum")
    print(result)
    
    result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    print(result)
    
    result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    print(result)


def test_run():
    print(run_python_file("calculator", "main.py"))
    print(run_python_file("calculator", "tests.py"))
    print(run_python_file("calculator", "../main.py"))
    print(run_python_file("calculator", "nonexistent.py"))


if __name__ == "__main__":
    # print("Testing...")
    # test_write()
    test_run()