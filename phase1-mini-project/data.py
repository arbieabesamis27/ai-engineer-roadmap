import pandas as pd

def load_data():
    data = {
        "name": ["Ana", "Ben", "Cara", "Dan", "Ella", "Frank", "Grace", "Hank", "Ivy", "Jack"],
        "age": [25, 30, None, 40, 22, 28, 33, 45, 29, 38],
        "score": [95, 82, 90, None, 88, 92, 85, 91, 87, 93]
    }
    return pd.DataFrame(data)

def clean_data(df):
    df["age"] = df["age"].fillna(df["age"].mean()).round(0)
    df["score"] = df["score"].fillna(0)
    return df


"""🎯 Project Goal

Build a small data analysis pipeline that:

Loads data

Cleans it

Analyzes statistics

Visualizes insights

This mirrors real ML preprocessing.


✅ CHECKPOINT (Phase 1 COMPLETE)

You've completed Phase 1 if you can:

Explain the full data flow
    The data flows from loading raw data, cleaning it (handling missing values), analyzing it (computing statistics), and finally visualizing the insights.

Run all scripts without errors

Describe at least 1 insight from the data
"""