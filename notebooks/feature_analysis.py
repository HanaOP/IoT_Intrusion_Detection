
import pandas as pd
import numpy as np

train_path = "dataset/raw/CICIOT23/train/train.csv"

chunks = pd.read_csv(train_path, chunksize=100000)

# Store statistics for numerical features
feature_stats = {}

for chunk in chunks:

    numerical_data = chunk.select_dtypes(include=np.number)

    for column in numerical_data.columns:

        if column not in feature_stats:
            feature_stats[column] = []

        feature_stats[column].append(
            numerical_data[column].describe()
        )

# Combine statistics from chunks
for column, stats_list in feature_stats.items():

    combined_stats = pd.concat(stats_list, axis=1)

    print("\nFeature:", column)
    print("Minimum:", combined_stats.loc["min"].min())
    print("Maximum:", combined_stats.loc["max"].max())
    print("Mean of chunk means:", combined_stats.loc["mean"].mean())
    print("Average standard deviation:", combined_stats.loc["std"].mean())
