from functions.run_python_file import run_python_file

def run_tests():
    # 1. Run main.py without args
    print('run_python_file("calculator", "main.py"):')
    print(run_python_file("calculator", "main.py"))
    print()

    # 2. Run main.py with expression
    print('run_python_file("calculator", "main.py", ["3 + 5"]):')
    print(run_python_file("calculator", "main.py", ["3 + 5"]))
    print()

    # 3. Run tests.py
    print('run_python_file("calculator", "tests.py"):')
    print(run_python_file("calculator", "tests.py"))
    print()

    # 4. Try to run outside working_directory
    print('run_python_file("calculator", "../main.py"):')
    print(run_python_file("calculator", "../main.py"))
    print()

    # 5. Try nonexistent file
    print('run_python_file("calculator", "nonexistent.py"):')
    print(run_python_file("calculator", "nonexistent.py"))
    print()

if __name__ == "__main__":
    run_tests()
