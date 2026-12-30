
import pandas as pd

# Load Titanic dataset
df = pd.read_csv("train.csv")

print("===== TITANIC DATASET =====")

# Display first five rows
print("\nFirst Five Rows:")
print(df.head())

# Display last five rows
print("\nLast Five Rows:")
print(df.tail())

# Dataset shape
print("\nDataset Shape:")
print(df.shape)

# Column names
print("\nDataset Columns:")
print(df.columns.tolist())

# Data types
print("\nData Types:")
print(df.dtypes)

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Target distribution
print("\nSurvival Distribution:")
print(df["Survived"].value_counts())

# Duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())