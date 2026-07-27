"""
Day 3 Solution: Loops, Conditionals & Data Structures
"""

students = [
    {"name": "Selam", "grade": 92},
    {"name": "Dawit", "grade": 78},
    {"name": "Hana", "grade": 65},
]

for s in students:
    if s["grade"] >= 90:
        print(f"{s['name']} got an A")
    elif s["grade"] >= 70:
        print(f"{s['name']} got a B")
    else:
        print(f"{s['name']} needs to review the material")

attempts = 0
while attempts < 3:
    print("Studying...")
    attempts += 1

total = 0
for s in students:
    total += s["grade"]
average = total / len(students)
print(f"Average grade: {average:.1f}")
