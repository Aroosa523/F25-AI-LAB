
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

# Load Dataset
df = pd.read_csv("train.csv")

print("Titanic Data Preprocessing")

# Select Input Features
X = df[["Pclass", "Sex", "Age", "SibSp",
        "Parch", "Fare", "Embarked"]]

# Select Target
y = df["Survived"]

# Numerical and Categorical Columns
numerical = ["Age", "SibSp", "Parch", "Fare"]
categorical = ["Pclass", "Sex", "Embarked"]

# Numerical Preprocessing
num_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median"))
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

# Fit only on Training Data
X_train_processed = preprocessor.fit_transform(X_train)

# Transform Testing Data
X_test_processed = preprocessor.transform(X_test)

print("\nOriginal Dataset Shape:", X.shape)
print("Training Data Shape:", X_train.shape)
print("Testing Data Shape:", X_test.shape)

print("\nProcessed Training Data:", X_train_processed.shape)
print("Processed Testing Data:", X_test_processed.shape)

print("\nPreprocessing Completed Successfully!")
