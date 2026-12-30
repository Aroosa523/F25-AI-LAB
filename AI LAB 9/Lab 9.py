
import pandas as pd

# Load dataset
df = pd.read_csv("Iris.csv")

# Display first five rows
print("First Five Rows:")
print(df.head())

# Display last five rows
print("\nLast Five Rows:")
print(df.tail())

# Display dataset shape
print("\nDataset Shape:")
print(df.shape)

# Display column names
print("\nDataset Columns:")
print(df.columns)

# Identify target column
print("\nTarget Column:")
print("Species")

# Identify input features
print("\nInput Features:")
print([
    "SepalLengthCm",
    "SepalWidthCm",
    "PetalLengthCm",
    "PetalWidthCm"
])
# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())