"""
1️⃣ Plot a histogram of score
2️⃣ Plot a scatter plot of age vs score
3️⃣ Add titles and labels

Use the same DataFrame from Day 5.
"""


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


data = {
    "name": ["Ana", "Ben", "Cara", "Dan", "Eve", "Frank", "Grace", "Hank", "Ivy", "Jack", "Kate"],
    "age": [25, 30, None, 40, 35, 28, 33, 45, 29, 38, 31],
    "score": [95, 82, 90, None, 88, 92, 85, 91, 87, 93, 89]
}

df = pd.DataFrame(data)

# # # Histogram of scores
# plt.hist(df["score"].dropna(), bins=5, color='skyblue', edgecolor='black')
# plt.title("Score Distribution")
# plt.xlabel("Scores")
# plt.ylabel("Frequency")
# plt.show()

# # # Scatter plot of age vs score
# plt.scatter(df["age"], df["score"], color='orange')
# plt.title("Age vs Score")
# plt.xlabel("Age")
# plt.ylabel("Score")
# plt.show()

# # Seaborn versions for cleaner plots
sns.histplot(df["score"].dropna(), kde=True, color='green')
plt.title("Score Distribution (Seaborn)")
plt.xlabel("Scores")
plt.ylabel("Frequency")
plt.show()

# sns.scatterplot(x="age", y="score", data=df, color='red')
# plt.title("Age vs Score (Seaborn)")
# plt.xlabel("Age")
# plt.ylabel("Score")
# plt.show()




"""
✅ CHECKPOINT

You're good if you can:

Explain what the histogram shows
    A histogram shows the distribution of a dataset by grouping scores into bins and displaying the frequency of scores within each bin. It helps to visualize how scores are spread out and identify patterns such as skewness or modality.

Explain what the scatter plot reveals
    A scatter plot reveals the relationship between two continuous variables, in this case, age and score. Each point represents an individual, allowing us to see trends, correlations, or clusters in the data.

Spot at least one insight from the plots
    A histogram shows the distribution of a dataset by grouping scores into bins and displaying the frequency of scores within each bin. It helps to visualize how scores are spread out and identify patterns such as skewness or modality.

    A scatter plot reveals the relationship between two continuous variables, in this case, age and score. Each point represents an individual, allowing us to see trends, correlations, or clusters in the data.

    One insight from the plots could be that there is no clear correlation between age and score based on the scatter plot, indicating that age may not be a significant factor in determining scores in this dataset.



✅ Phase 1  Day 6 PASSED

You can now:

Load real data

Clean it

Analyze it

Visualize insights

This is non-negotiable AI Engineer skill.
"""