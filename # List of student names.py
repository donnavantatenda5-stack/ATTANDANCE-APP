# List of student names
students = ["Donnavan", "Don", "Hope", "Brian"]

# Ask user for input
name = input("Enter student name: ")

# Normalize input (case insensitive)
if name.capitalize() in students:
    print("Student is on the list")
else:
    print("Student is not on the list")