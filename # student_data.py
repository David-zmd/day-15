# student_data.py

# Function to calculate grade based on marks
def calculate_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "F"

# List of dictionaries to store student data
students = [
    {"name": "Alice", "age": 20, "marks": 92},
    {"name": "Bob", "age": 21, "marks": 85},
    {"name": "Charlie", "age": 19, "marks": 73},
    {"name": "David", "age": 22, "marks": 67},
    {"name": "Eve", "age": 20, "marks": 95}
]

# Add grade to each student's dictionary
for student in students:
    student["grade"] = calculate_grade(student["marks"])

# Print formatted report
print("Student Report")
print("-" * 40)

for student in students:
    print(f"Name: {student['name']}, Age: {student['age']}, Marks: {student['marks']}, Grade: {student['grade']}")
