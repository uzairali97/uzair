# Question 1
# Student Records Dictionary

student_records = {
    "student_001": {
        "name": "John",
        "age": 19,
        "major": "Computer Science",
        "grades": [85, 92, 78]
    },
    "student_002": {
        "name": "Sarah",
        "age": 20,
        "major": "Biology",
        "grades": [90, 88, 95]
    }
}

# Display student records
print("Student Records:")
print()
for student_id, student_info in student_records.items():
    print(f"ID: {student_id}")
    print(f"  Name: {student_info['name']}")
    print(f"  Age: {student_info['age']}")
    print(f"  Major: {student_info['major']}")
    print(f"  Grades: {student_info['grades']}")
    print(f"  Average Grade: {sum(student_info['grades']) / len(student_info['grades']):.2f}")
    print()
