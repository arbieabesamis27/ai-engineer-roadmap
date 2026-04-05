import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error,r2_score
import numpy as np
import matplotlib.pyplot as plt

# Dataset
data = {
    "hours_studied": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15],
    "score": [50, 55, 65, 70, 80, 85, 90, 95, 100, 105, 110, 115, 120, 125, 130]
}

# Create DataFrame
df = pd.DataFrame(data)

# Prepare data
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
rmse = np.sqrt(mse)
r2 = r2_score(y_test, predictions)
print("MSE:", mse)
print("RMSE:", rmse)
print("R² Score:", r2)

#output:
# MSE: 7.719262053994221
# RMSE: 2.7783559984268074
# R² Score: 0.9905478423828642

# Interpret results
plt.scatter(X_test, y_test, label="Actual")
plt.scatter(X_test, predictions, label="Predicted")
plt.legend()
plt.show()

#Is the model good?
# “The model performs very well on this dataset, but the dataset is perfectly linear. In real-world scenarios, performance may be lower due to noise and non-linear patterns.”

