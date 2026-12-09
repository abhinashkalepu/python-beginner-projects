print("STUDENT PERFORMANCE ANALYTICS DASHBOARD")
print("----------------------------------------")

students = [
    {"name": "Abhinash", "marks": 85},
    {"name": "Rahul", "marks": 92},
    {"name": "Priya", "marks": 78},
    {"name": "Arjun", "marks": 65},
    {"name": "Sneha", "marks": 95}
]

total = 0

for student in students:
    print(student["name"], "-", student["marks"])
    total += student["marks"]

average = total / len(students)

print("----------------------------------------")
print("Total Students:", len(students))
print("Average Marks:", average)

top_student = max(students, key=lambda x: x["marks"])

print("Top Performer:", top_student["name"])
print("Highest Marks:", top_student["marks"])