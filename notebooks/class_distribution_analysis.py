
import pandas as pd
import matplotlib.pyplot as plt

# Dataset paths
train_path = "dataset/raw/CICIOT23/train/train.csv"
valid_path = "dataset/raw/CICIOT23/validation/validation.csv"
test_path = "dataset/raw/CICIOT23/test/test.csv"


# Function to count classes
def get_class_counts(file_path):

    chunks = pd.read_csv(file_path, chunksize=100000)

    class_counts = {}

    for chunk in chunks:

        counts = chunk["label"].value_counts()

        for label, count in counts.items():

            if label in class_counts:
                class_counts[label] += count
            else:
                class_counts[label] = count

    return class_counts


# Get class counts for all datasets
train_counts = get_class_counts(train_path)
valid_counts = get_class_counts(valid_path)
test_counts = get_class_counts(test_path)


# Combine results into one DataFrame
distribution = pd.DataFrame({
    "Training": train_counts,
    "Validation": valid_counts,
    "Testing": test_counts
})

distribution = distribution.fillna(0).astype(int)

print("CLASS DISTRIBUTION COMPARISON")
print(distribution)


# Calculate class percentages
percentages = distribution.div(distribution.sum(axis=0), axis=1) * 100

print("\nCLASS DISTRIBUTION IN PERCENTAGE")
print(percentages.round(3))


# Plot class distribution
percentages.plot(kind="bar", figsize=(18, 7))

plt.title("Class Distribution Across Train, Validation and Test")
plt.xlabel("Attack Classes")
plt.ylabel("Percentage of Records (%)")
plt.xticks(rotation=90)
plt.legend(title="Dataset")
plt.tight_layout()

plt.show()
