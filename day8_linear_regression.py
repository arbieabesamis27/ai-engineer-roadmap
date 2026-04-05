import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

# Dataset
data = {
    "hours_studied": [1, 2, 3, 4, 5],
    "score": [50, 55, 65, 70, 80]
}

df = pd.DataFrame(data)

X = df[["hours_studied"]]
y = df["score"]



# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)


# Predict
predictions = model.predict(X_test)
# Evaluate
mse = mean_squared_error(y_test, predictions)
print("MSE:", mse)

# Output:
# MSE: 4.59183673469389

coef = model.coef_[0]
intercept = model.intercept_
print(f"Model equation: score = {coef:.2f} * hours_studied + {intercept:.2f}")

# Output:
# Model equation: score = 7.29 * hours_studied + 42.57

"""
What does the coefficient mean?
    The coefficient represents the change in the predicted score for each additional hour studied. For example, if the coefficient is 7.5, it means that for every extra hour a student studies, their score is expected to increase by 7.5 points on average.

What does the intercept mean?
    The intercept represents the predicted score when the number of hours studied is zero. It's the baseline score that a student would have without studying any hours.
"""

"""
✅ CHECKPOINT

You understand Day 8 if:

You can explain train vs test
    You know how to interpret coefficients and intercepts

You know what the model learned
    The model learned the relationship between hours studied and test scores, represented by the equation: score = 7.29 * hours_studied + 42.57.

You understand what MSE measures
    MSE measures the average squared difference between the predicted scores and the actual scores. A lower MSE indicates better model performance.
"""