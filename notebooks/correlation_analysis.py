
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

train_path = "dataset/raw/CICIOT23/train/train.csv"

# Load a sample of 100,000 records
df = pd.read_csv(train_path, nrows=100000)

# Separate numerical features from the label
X = df.drop("label", axis=1)

# Remove the three features identified earlier
X = X.drop(["Telnet", "IRC", "LLC"], axis=1)

print("Dataset shape:", X.shape)

# Calculate correlation between features
correlation_matrix = X.corr()


# Find highly correlated feature pairs

threshold = 0.90

high_correlations = []

for i in range(len(correlation_matrix.columns)):

    for j in range(i + 1, len(correlation_matrix.columns)):

        correlation = correlation_matrix.iloc[i, j]

        if abs(correlation) >= threshold:

            feature_1 = correlation_matrix.columns[i]
            feature_2 = correlation_matrix.columns[j]

            high_correlations.append(
                (feature_1, feature_2, correlation)
            )

print("\nHIGHLY CORRELATED FEATURE PAIRS")

for feature_1, feature_2, correlation in high_correlations:

    print(
        feature_1,
        "<->",
        feature_2,
        ":",
        round(correlation, 4)
    )

print("\nTotal highly correlated pairs:", len(high_correlations))
