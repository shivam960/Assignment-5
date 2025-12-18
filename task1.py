students = {
    "Alice": 85,
    "Bob": 90,
    "Charlie": 78,
    "David": 92,
    "Eve": 88
}

name = input("Enter the student's name: ")
if name in students:
    print("Marks of", name, ":", students[name])
else:
    print("Student not found in the record.")
