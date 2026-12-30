
import pandas as pd

# Step 1: Load processed dataset
df = pd.read_csv("iris_processed.csv")

print("Dataset Loaded Successfully!")

print("\nFirst Five Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)


# Step 2: Separate Features (X) and Target (y)

X = df.drop(["Id", "Species"], axis=1)
y = df["Species"]

print("\nInput Features (X):")
print(X.head())

print("\nTarget (y):")
print(y.head())

print("\nFeatures Shape:", X.shape)
print("Target Shape:", y.shape)


# Step 3: Split data into training and testing sets

from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print("\nTraining and Testing Data:")
print("X_train shape:", X_train.shape)
print("X_test shape:", X_test.shape)
print("y_train shape:", y_train.shape)
print("y_test shape:", y_test.shape)



# Step 4: Create Machine Learning Model

from sklearn.linear_model import LogisticRegression

model = LogisticRegression(max_iter=200)

# Step 5: Train the model

model.fit(X_train, y_train)

print("\nModel Trained Successfully!")

# Step 6: Make Predictions

y_pred = model.predict(X_test)

print("\nPredicted Values:")
print(y_pred)

print("\nActual Values:")
print(y_test.values)

# Step 7: Evaluate the Model

from sklearn.metrics import accuracy_score
from sklearn.metrics import precision_score
from sklearn.metrics import recall_score
from sklearn.metrics import f1_score
from sklearn.metrics import confusion_matrix

accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred, average="weighted")
recall = recall_score(y_test, y_pred, average="weighted")
f1 = f1_score(y_test, y_pred, average="weighted")

print("\nModel Evaluation Results:")
print("Accuracy:", accuracy)
print("Precision:", precision)
print("Recall:", recall)
print("F1 Score:", f1)

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))


# Step 8: Save the Trained Model

import joblib

joblib.dump(model, "iris_model.pkl")

print("\nModel Saved Successfully!")

# Step 9: Load the Saved Model

loaded_model = joblib.load("iris_model.pkl")

print("\nSaved Model Loaded Successfully!")

# Test the loaded model
test_prediction = loaded_model.predict(X_test.iloc[[0]])

print("Prediction using Saved Model:", test_prediction)
print("Actual Value:", y_test.iloc[0])