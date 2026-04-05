def analyze(df):
    return {
        "mean_score": df["score"].mean(),
        "max_score": df["score"].max(),
        "min_score": df["score"].min()
    }
