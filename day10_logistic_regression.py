import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

# Dataset
data = {
    "hours_studied" : [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 1, 2, 3, 4, 5],
    "passed" : [0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 1]
}

df = pd.DataFrame(data)

# Prepare data
X = df[["hours_studied"]]
y = df["passed"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size = 0.25, random_state=42)

#Train model
model = LogisticRegression()
model.fit(X_train,y_train)

# Predict
predictions = model.predict(X_test)
model_probabilities = model.predict_proba(X_test)[:,1]

print("Predictions:", predictions)
print("Probabilities:\n", model_probabilities)

# Evaluate
accuracy = accuracy_score(y_test, predictions)
report = classification_report(y_test, 
predictions)  

print("Accuracy:", accuracy)
print(classification_report(y_test, predictions))


# Output:
# Predictions: [1 0 0 0]
# Probabilities:
#  [0.99944895 0.04264318 0.01168016 0.38753208]
# Accuracy: 1.0
#               precision    recall  f1-score   support

#            0       1.00      1.00      1.00         3
#            1       1.00      1.00      1.00         1

#     accuracy                           1.00         4
#    macro avg       1.00      1.00      1.00         4
# weighted avg       1.00      1.00      1.00         4

# What does probability mean?
# The probability indicates the likelihood that a given input belongs to the positive class (passed = 1). For example, a probability of 0.99944895 means that the model is highly confident that the student will pass based on the hours studied, while a probability of 0.04264318 indicates a low likelihood of passing.

#When does it predict “1”?
# The model predicts "1" (passed) when the predicted probability of passing is greater than or equal to a certain threshold, which is typically 0.5 by default. In this case, if the probability of passing is 0.5 or higher, the model will classify the student as having passed (1), otherwise it will classify them as not having passed (0).