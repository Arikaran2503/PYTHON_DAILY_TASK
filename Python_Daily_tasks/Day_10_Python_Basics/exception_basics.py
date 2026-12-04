# ZeroDivisionError
try:
    print(10 / 0)
except ZeroDivisionError:
    print("Cannot divide by zero!")

# ValueError
try:
    number = int("hello")
except ValueError:
    print("Invalid number!")

# NameError
try:
    print(student_name)
except NameError:
    print("Variable is not defined!")
