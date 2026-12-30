
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

train_path = "dataset/raw/CICIOT23/train/train.csv"

# Read the dataset in chunks
chunks = pd.read_csv(train_path, chunksize=100000)

sample_list = []

# Take 2% of records from every chunk
for chunk in chunks:

    sample = chunk.sample(frac=0.02, random_state=42)

    sample_list.append(sample)

# Combine all samples into one DataFrame
df = pd.concat(sample_list, ignore_index=True)

# Separate features and labels
X = df.drop("label", axis=1)

# Remove previously identified features
X = X.drop(["Telnet", "IRC", "LLC"], axis=1)

print("Dataset shape:", X.shape)

# Calculate correlation
correlation_matrix = X.corr()

# Find highly correlated feature pairs
threshold = 0.90

high_correlations = []

for i in range(len(correlation_matrix.columns)):

    for j in range(i + 1, len(correlation_matrix.columns)):

        correlation = correlation_matrix.iloc[i, j]

        if pd.notna(correlation) and abs(correlation) >= threshold:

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

# Plot heatmap
plt.figure(figsize=(18, 14))

sns.heatmap(
    correlation_matrix,
    cmap="coolwarm",
    vmin=-1,
    vmax=1
)

plt.title("Correlation Heatmap - Representative Training Sample")
plt.tight_layout()
plt.show()
