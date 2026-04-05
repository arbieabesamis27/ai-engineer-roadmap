import matplotlib.pyplot as plt
import seaborn as sns
from data import load_data, clean_data
from analysis import analyze

def plot_data(df):
    sns.histplot(df["score"], kde=True)
    plt.title("Score Distribution")
    plt.show()

    sns.scatterplot(x="age", y="score", data=df)
    plt.title("Age vs Score")
    plt.show()


df = load_data()
print("Raw Data:")
print(df)

clean_data(df)
print("Cleaned Data:")
print(df)

print("Analysis Results:")
print(analyze(df))

print("Visualizations:")
plot_data(df)