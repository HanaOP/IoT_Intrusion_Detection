
import pandas as pd

train_path = "dataset/raw/CICIOT23/train/train.csv"

features_to_check = [
    ("Rate", "Srate"),
    ("Std", "Radius")
]

chunks = pd.read_csv(train_path, chunksize=100000)

results = {
    pair: {"same": 0, "different": 0}
    for pair in features_to_check
}

for chunk in chunks:

    for feature_1, feature_2 in features_to_check:

        same_values = chunk[feature_1] == chunk[feature_2]

        results[(feature_1, feature_2)]["same"] += same_values.sum()

        results[(feature_1, feature_2)]["different"] += (~same_values).sum()


print("IDENTICAL FEATURE ANALYSIS")

for pair, counts in results.items():

    print("\nFeatures:", pair)

    print("Same values:", counts["same"])
    print("Different values:", counts["different"])
