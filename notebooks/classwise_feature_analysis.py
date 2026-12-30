
import pandas as pd
import math

# --------------------------------------------------
# 1. Dataset path and selected features
# --------------------------------------------------

train_path = "dataset/raw/CICIOT23/train/train.csv"

features = ["IAT", "Number", "Weight", "Std", "Radius", "Max"]

# Dictionary to store statistics for every class
class_stats = {}

# Read the dataset in chunks to avoid memory problems
chunks = pd.read_csv(train_path, chunksize=100000)

print("Starting class-wise feature analysis...")


# --------------------------------------------------
# 2. Calculate statistics chunk by chunk
# --------------------------------------------------

for chunk in chunks:

    # Calculate count, mean and variance for each class
    grouped = chunk.groupby("label")[features].agg(
        ["count", "mean", "var"]
    )

    for label, row in grouped.iterrows():

        if label not in class_stats:
            class_stats[label] = {}

        for feature in features:

            n2 = int(row[(feature, "count")])
            mean2 = row[(feature, "mean")]
            var2 = row[(feature, "var")]

            if n2 <= 1 or pd.isna(var2):
                m2_2 = 0.0
            else:
                m2_2 = var2 * (n2 - 1)

            # Initialize statistics for a new feature
            if feature not in class_stats[label]:
                class_stats[label][feature] = {
                    "count": 0,
                    "mean": 0.0,
                    "M2": 0.0
                }

            stats = class_stats[label][feature]

            n1 = stats["count"]

            # First chunk containing this class
            if n1 == 0:

                stats["count"] = n2
                stats["mean"] = mean2
                stats["M2"] = m2_2

            # Combine statistics from multiple chunks
            else:

                delta = mean2 - stats["mean"]

                total_count = n1 + n2

                new_mean = (
                    stats["mean"] + delta * n2 / total_count
                )

                new_M2 = (
                    stats["M2"]
                    + m2_2
                    + delta ** 2 * n1 * n2 / total_count
                )

                stats["count"] = total_count
                stats["mean"] = new_mean
                stats["M2"] = new_M2


# --------------------------------------------------
# 3. Calculate final class-wise mean and standard deviation
# --------------------------------------------------

results = []

for label in sorted(class_stats):

    row = {
        "Class": label,
        "Total_Records": class_stats[label][features[0]]["count"]
    }

    for feature in features:

        stats = class_stats[label][feature]

        count = stats["count"]
        mean = stats["mean"]
        M2 = stats["M2"]

        # Calculate sample standard deviation
        std = math.sqrt(M2 / (count - 1)) if count > 1 else 0.0

        row[feature + "_Mean"] = mean
        row[feature + "_Std"] = std

    results.append(row)


# Convert results into a DataFrame
results_df = pd.DataFrame(results)


# --------------------------------------------------
# 4. Display the results
# --------------------------------------------------

print("\nClass-wise statistics for the full training dataset:")

print(results_df.to_string(index=False))

print("\nTotal classes analysed:", len(results_df))


# --------------------------------------------------
# 5. Save results to CSV
# --------------------------------------------------

output_path = "results/classwise_feature_statistics.csv"

results_df.to_csv(output_path, index=False)

print("\nResults saved to", output_path)


# --------------------------------------------------
# 6. Verify the saved CSV file
# --------------------------------------------------

df = pd.read_csv(output_path)

print("\n========== VERIFICATION ==========")

print("Number of classes:", len(df))

print("Total records:", df["Total_Records"].sum())

print("Duplicate classes:", df["Class"].duplicated().sum())

print("==================================")
