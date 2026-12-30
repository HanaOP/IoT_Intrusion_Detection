import pandas as pd
import numpy as np
# Lesson 1 – Features (X) and Labels (y)

# Load a small sample of the training dataset
file_path = "dataset/raw/CICIOT23/train/train.csv"

df = pd.read_csv(file_path, nrows=1000)

# Separate features and labels
X = df.drop("label", axis=1)
y = df["label"]

# Display the results
print("Features (X):")
print(X.head())

print("\nLabels (y):")
print(y.head())

print("\nShape of X:", X.shape)
print("Shape of y:", y.shape)


# Lesson 2 – Missing values - Check missing values in each column
print("\nMissing values in each column:")
print(df.isnull().sum())

# Count total missing values
total_missing = df.isnull().sum().sum()

print("\nTotal missing values:", total_missing)

# Lesson 3 – Infinite values



# Check infinite values in each column
infinite_values = np.isinf(X).sum()

print("\nInfinite values in each column:")
print(infinite_values)

# Count total infinite values
total_infinite = infinite_values.sum()

print("\nTotal infinite values:", total_infinite)

# Lesson 4 – Duplicate records

# Check duplicate records
duplicate_count = df.duplicated().sum()

print("\nNumber of duplicate records:", duplicate_count)

# Lesson 5 – Feature scaling using Standardization (StandardScaler)

# values = [10, 20, 30, 40, 50]
# After standardization, the values will be centered around zero, with a standard deviation of approximately one.
# The transformed values can be negative, positive, or zero. They are not restricted to the range 0–1.

from sklearn.preprocessing import StandardScaler

# Sample network traffic features
data = np.array([
    [10, 1000],
    [20, 2000],
    [30, 3000],
    [40, 4000],
    [50, 5000]
])

# Create a StandardScaler object
scaler = StandardScaler()

# Fit and transform the data
scaled_data = scaler.fit_transform(data)

print("Original data:")
print(data)

print("\nScaled data:")
print(scaled_data)

# Lesson 6 – Label Encoding
# Dataset labels are text values such as DDoS-ACK_Fragmentation. LSTM models need numerical labels, so we'll learn how to convert these text labels into numbers.
from sklearn.preprocessing import LabelEncoder

# Create a LabelEncoder object
label_encoder = LabelEncoder()

# Convert text labels into numbers
encoded_labels = label_encoder.fit_transform(y)

print("\nOriginal labels:")
print(y.head())

print("\nEncoded labels:")
print(encoded_labels[:5])

# Convert encoded numbers back into original labels
original_labels = label_encoder.inverse_transform(encoded_labels[:5])

print("\nDecoded labels:")
print(original_labels)

print("\nClass names:")
print(label_encoder.classes_)