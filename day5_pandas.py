import pandas as pd

"""
Task 1

Create this DataFrame:

Task 2

Print .head()

Print .info()

Print .describe()

Task 3

Filter students with score >= 90

Fill missing ages with the mean age

Fill missing scores with 0
"""
data = {
    "name": ["Ana", "Ben", "Cara", "Dan"],
    "age": [25, 30, None, 40],
    "score": [95, 82, 90, None]
}
# Task 1
df = pd.DataFrame(data)

# Task 2
print("DataFrame head:")
print(df.head())

print("DataFrame info:")
print(df.info())
print("DataFrame description:")
print(df.describe())

# Task 3
filtered_df = df[df["score"] >= 90]
df["age"] = df["age"].fillna(df["age"].mean()).round(0)
df["score"] = df["score"].fillna(0)

print("Filtered DataFrame (score >= 90):")
print(filtered_df)
print("DataFrame after filling missing values:")
print(df)


"""
✅ CHECKPOINT

You're ready if you can:

Explain what a DataFrame:
    A DataFrame is a 2-dimensional labeled data structure in pandas, similar to a table in a database or an Excel spreadsheet, that allows for easy data manipulation and analysis.

Filter rows confidently

Handle missing values without guessing


✅ Phase 1  Day 5 PASSED

You now know:

How to inspect real datasets

How to filter rows

How to handle missing values safely

This is core ML preprocessing skill.
"""