
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC

from sklearn.metrics import accuracy_score

# Load Dataset
df = pd.read_csv("train.csv")

print("===== TITANIC MODEL TRAINING =====")

# Select Features and Target
X = df[["Pclass", "Sex", "Age", "SibSp",
        "Parch", "Fare", "Embarked"]]

y = df["Survived"]

# Select Columns
numerical = ["Age", "SibSp", "Parch", "Fare"]
categorical = ["Pclass", "Sex", "Embarked"]

# Numerical Preprocessing
num_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

# Categorical Preprocessing
cat_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

# Combine Preprocessing
preprocessor = ColumnTransformer([
    ("num", num_pipeline, numerical),
    ("cat", cat_pipeline, categorical)
])

# Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Create Four Models
models = {
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Decision Tree": DecisionTreeClassifier(random_state=42),
    "Random Forest": RandomForestClassifier(
        n_estimators=100, random_state=42
    ),
    "SVM": SVC()
}

results = []

best_accuracy = 0
best_model = None
best_name = ""

# Train and Test Models
for name, model in models.items():

    pipeline = Pipeline([
        ("preprocessing", preprocessor),
        ("model", model)
    ])

    pipeline.fit(X_train, y_train)

    predictions = pipeline.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    results.append([name, accuracy])

    print("\nModel:", name)
    print("Accuracy:", round(accuracy * 100, 2), "%")

    if accuracy > best_accuracy:
        best_accuracy = accuracy
        best_model = pipeline
        best_name = name

# Comparison Table
print("\n===== MODEL COMPARISON =====")

result_df = pd.DataFrame(
    results,
    columns=["Model", "Accuracy"]
)

result_df["Accuracy"] = (
    result_df["Accuracy"] * 100
).round(2)

print(result_df.to_string(index=False))

# Save Best Model
joblib.dump(best_model, "model.pkl")

print("\nBest Model:", best_name)
print("Best Accuracy:", round(best_accuracy * 100, 2), "%")
print("Best Model Saved Successfully!")
