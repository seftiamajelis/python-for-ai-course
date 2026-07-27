"""
Day 4 Solution: Functions & Error Handling
"""


def calculate_average(numbers):
    return sum(numbers) / len(numbers)


try:
    print(calculate_average([]))
except ZeroDivisionError:
    print("Can't calculate an average of an empty list.")


def safe_int_input(prompt):
    while True:
        raw = input(prompt)
        try:
            return int(raw)
        except ValueError:
            print("That's not a number, try again.")


if __name__ == "__main__":
    age = safe_int_input("Enter your age: ")
    grades = [85, 92, 78, 90]
    print(f"Age: {age}")
    print(f"Average grade: {calculate_average(grades):.1f}")
