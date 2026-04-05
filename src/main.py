from sklearn.linear_model import LinearRegression
import numpy as np

# Sample historical data (features X and target y)
# In a real scenario, this would be a larger dataset
X = np.array([1, 2, 3, 4, 5]).reshape(-1, 1) # Must be a 2D array/list of lists
y = np.array([2, 4, 5, 4, 6])

# Create and train the model
model = LinearRegression()
model.fit(X, y)

# Predict the next value (e.g., for X=6)
next_X = np.array([6]).reshape(-1, 1)
prediction = model.predict(next_X)

print(f"Predicted value for X=6: {prediction[0]}")
