
import pandas as pd

# Load the same dataset from Lab 9
df = pd.read_csv("iris.csv")

# Display first five rows
print("FIRST FIVE ROWS:")
print(df.head())

# Display last five rows
print("\nLAST FIVE ROWS:")
print(df.tail())

# Display number of rows and columns
print("\nDATASET SHAPE:")
print(df.shape)

# Display column names
print("\nCOLUMN NAMES:")
print(df.columns)

# Display dataset information
print("\nDATASET INFORMATION:")
df.info()

# Display descriptive statistics
print("\nDESCRIPTIVE STATISTICS:")
print(df.describe())

# Check missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())

# Check duplicate rows
print("\nDUPLICATE COUNT:")
print(df.duplicated().sum())


import matplotlib.pyplot as plt

# Create histogram
plt.figure(figsize=(8, 5))

plt.hist(df["SepalLengthCm"], bins=10, edgecolor="black")

plt.title("Distribution of Sepal Length")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Frequency")

plt.show()


# STEP 5: DATA PREPROCESSING

# Create a copy of original dataset
cleaned_df = df.copy()

print("\nBEFORE PREPROCESSING:")
print("Rows:", cleaned_df.shape[0])

# Remove exact duplicate rows
cleaned_df = cleaned_df.drop_duplicates()

# Handle missing values
for column in cleaned_df.columns:
    if cleaned_df[column].isnull().sum() > 0:
        if cleaned_df[column].dtype == "object":
            cleaned_df[column] = cleaned_df[column].fillna(
                cleaned_df[column].mode()[0]
            )
        else:
            cleaned_df[column] = cleaned_df[column].fillna(
                cleaned_df[column].median()
            )

# Check data types
print("\nDATA TYPES AFTER CLEANING:")
print(cleaned_df.dtypes)

# Encode categorical column
cleaned_df["Species"] = cleaned_df["Species"].astype("category").cat.codes

print("\nENCODED SPECIES:")
print(cleaned_df["Species"].value_counts())

# Separate features and target
X = cleaned_df.drop("Species", axis=1)
y = cleaned_df["Species"]

print("\nINPUT FEATURES:")
print(X.head())

print("\nTARGET:")
print(y.head())

# Display after preprocessing
print("\nAFTER PREPROCESSING:")
print("Rows:", cleaned_df.shape[0])
print("Columns:", cleaned_df.shape[1])
print("Missing Values:", cleaned_df.isnull().sum().sum())
print("Duplicates:", cleaned_df.duplicated().sum())

# Save cleaned dataset
cleaned_df.to_csv("iris_processed.csv", index=False)

print("\nProcessed dataset saved successfully!")


# Save processed dataset
cleaned_df.to_csv("iris_processed.csv", index=False)

print("\nProcessed dataset saved successfully!")

# Check file location
import os
print("File location:", os.path.abspath("iris_processed.csv"))
print("File exists:", os.path.exists("iris_processed.csv"))
