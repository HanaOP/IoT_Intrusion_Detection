import pandas as pd

df = pd.read_csv("dataset/raw/CICIOT23/train/train.csv",nrows=1000)
print(df.head())
print("Shape:", df.shape)
print("Columns : ",df.columns.tolist())
print("\nDataset Information:")
df.info()
print("\nMissing values in each column:")
print(df.isnull().sum())

print("\nTotal missing values:")
print(df.isnull().sum().sum())

print("\nClass distribution:")
print(df["label"].value_counts())

import matplotlib.pyplot as plt

class_counts = df["label"].value_counts()

class_counts.plot(kind="bar", figsize=(14, 6))

plt.title("Class Distribution in Training Sample")
plt.xlabel("Traffic Class")
plt.ylabel("Number of Records")
plt.xticks(rotation=90)
plt.tight_layout()

plt.show()