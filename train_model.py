import os

import joblib
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split

# Step 1 - Load and explore the dataset
iris = load_iris()
X, y = (
    iris.data,
    iris.target,
)  # one row of X = one flower's 4 measurements (cm), one value of y = its species (0/1/2)

print("Number of samples:", X.shape[0])
print("Number of features:", X.shape[1])
print("Feature names:", iris.feature_names)
print("Class names:", iris.target_names.tolist())

# Step 2 - Create training (80%) and test (20%) sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42
)
print("\nTraining samples:", len(X_train))
print("Test samples:", len(X_test))

# Step 3 - Choose and train a classifier
model = LogisticRegression()
model.fit(X_train, y_train)

# Step 4 - Make predictions
y_pred = model.predict(X_test)
print("\nActual vs predicted (first 10):")
for actual, predicted in zip(y_test[:10], y_pred[:10]):
    print(f"  {iris.target_names[actual]:<12} {iris.target_names[predicted]}")

# Step 5 - Evaluate the model
accuracy = accuracy_score(y_test, y_pred)
print("\nTest Accuracy:", accuracy)

cm = confusion_matrix(y_test, y_pred)
print(
    f"Confusion Matrix (rows = actual, columns = predicted, order: {iris.target_names.tolist()})"
)
print(cm)
print("Correct:", cm.trace(), "Incorrect:", cm.sum() - cm.trace())

# Step 6 - Save the trained model
joblib.dump(model, "model.joblib")
print("\nmodel.joblib created:", os.path.exists("model.joblib"))

# Step 7 - Load and reuse the model (no fit() here)
loaded_model = joblib.load("model.joblib")
loaded_pred = loaded_model.predict(X_test)
loaded_accuracy = accuracy_score(y_test, loaded_pred)
print("Original model accuracy:", accuracy)
print("Loaded model accuracy:", loaded_accuracy)
print("Same predictions:", (loaded_pred == y_pred).all())
