with open("notes.txt", "w") as file:
    file.write("Python File Handling\n")
    file.write("Learning read and write operations.")
print("File written successfully!")

with open("notes.txt", "r") as file:
    content = file.read()
    print("\nFile Content:")
    print(content)
print("\nFile automatically closed:", file.closed)
