"""
Task 1

Print mean
Print standard deviation

Task 2

Normalize the scores:
Print the result.

Task 3

Create a 2D array:
Print second column
Print last row
"""
import numpy as np

# Task 1
scores = np.array([70, 85, 90, 60, 95])

mean_score = np.mean(scores)
std_deviation = np.std(scores)

print("Mean score:", mean_score)
print("Standard deviation:", std_deviation)

# Task 2
normalized = (scores - scores.mean()) / scores.std()
print("Normalized scores:", normalized)

#Task 3

data = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print("Second column:", data[:, 1])
print("Last row:", data[-1])

"""
✅ CHECKPOINT

You understand Day 4 if you can:

Explain what .shape means
    .shape returns a tuple indicating the dimensions of the array.

Use slicing without guessing
    Slicing allows you to access specific parts of an array using indices.

Explain normalization in plain English
    Normalization is the process of adjusting values measured on different scales to a common scale, often to improve the performance of machine learning algorithms.

    You're progressing very smoothly — no red flags at all.
"""