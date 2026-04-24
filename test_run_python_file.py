from functions.run_python_file import run_python_file

# Should print out calculator's usage instructions
print(run_python_file("calculator", "main.py"))

# Should run calculator in a badly rendered way
print(run_python_file("calculator", "main.py", ["3 + 5"]))

# Should run the tests for the calculator
print(run_python_file("calculator", "tests.py"))

# Should return an error
print(run_python_file("calculator", "../main.py"))

# Should return an error
print(run_python_file("calculator", "nonexistent.py"))

# Should return an error
print(run_python_file("calculator", "lorem.txt"))