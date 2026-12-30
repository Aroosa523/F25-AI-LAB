
import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("train.csv")

print("Titanic Dataset EDA")

# 1. Survival Count
print("\nSurvival Count:")
print(df["Survived"].value_counts())

df["Survived"].value_counts().plot(kind="bar")
plt.title("Survival Count")
plt.xlabel("Survived (0=No, 1=Yes)")
plt.ylabel("Passengers")
plt.show()


# 2. Survival According to Gender
print("\nSurvival According to Gender:")
print(pd.crosstab(df["Sex"], df["Survived"]))

pd.crosstab(df["Sex"], df["Survived"]).plot(kind="bar")
plt.title("Gender and Survival")
plt.xlabel("Gender")
plt.ylabel("Passengers")
plt.show()


# 3. Survival According to Passenger Class
print("\nSurvival According to Passenger Class:")
print(pd.crosstab(df["Pclass"], df["Survived"]))

pd.crosstab(df["Pclass"], df["Survived"]).plot(kind="bar")
plt.title("Passenger Class and Survival")
plt.xlabel("Passenger Class")
plt.ylabel("Passengers")
plt.show()

print("\nEDA Completed Successfully!")
