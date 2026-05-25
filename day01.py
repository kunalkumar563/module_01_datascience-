# Day 1: Student Grade Analyzer
students = {
    "Kunal": [85, 90, 88],
    "Rahul": [70, 65, 72],
    "Aman": [95, 92, 96],
    "Rohit": [60, 58, 65]
}

print("Student Grade Analyzer")
print("-----------------------")

highest_avg = 0
topper = ""

for name, marks in students.items():
    avg = sum(marks) / len(marks)

    if avg >= 90:
        grade = 'A'
    elif avg >= 75:
        grade = 'B'
    elif avg >= 60:
        grade = 'C'
    else:
        grade = 'D'

    print(f"Name: {name}")
    print(f"Marks: {marks}")
    print(f"Average: {avg:.2f}")
    print(f"Grade: {grade}")
    print()

    if avg > highest_avg:
        highest_avg = avg
        topper = name

print(f"Topper: {topper} ({highest_avg:.2f})")

