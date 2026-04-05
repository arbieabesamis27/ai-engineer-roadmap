"""
Task 1

Given:
numbers = [1, 2, 3, 4, 5, 6]


Create:
A list of squares
A list of only odd numbers

Task 2

Given:
students = [
    {"name": "Ana", "score": 95},
    {"name": "Ben", "score": 82},
    {"name": "Cara", "score": 90}
]

Create a list of:
Names of students who scored 90 or above

Task 3 (Important)

From the students list, create a dictionary:
{
  "Ana": 95,
  "Cara": 90
}

"""

#Task 1
numbers = [1, 2, 3, 4, 5, 6]

squares = [x**2 for x in numbers]
odd_numbers = [x for x in numbers if x % 2 != 0]

# Task 2

students = [
    {"name": "Ana", "score": 95},
    {"name": "Ben", "score": 82},
    {"name": "Cara", "score": 90}
]

passed = [student["name"] for student in students if student["score"] >= 90]

# Task 3

passed_students = {
    student["name"]: student["score"]
    for student in students
    if student["score"] >= 90
}

print("Squares:", squares)
print("Odd numbers:", odd_numbers)
print("Passed students:", passed)
print("Passed students with scores:", passed_students)

"""
✅ CHECKPOINT

You're good if you can:

Write list comprehensions without loops

Extract fields from nested dictionaries

Explain why comprehensions are useful
    Comprehensions are useful because they provide a concise and readable way to create lists, dictionaries, and sets in Python. They eliminate the need for explicit loops and make the code more expressive and easier to understand.

✅ Phase 1  Day 2 PASSED

You clearly understand:

Data transformation

Filtering

Mapping

Pythonic style

This is a strong foundation.
"""