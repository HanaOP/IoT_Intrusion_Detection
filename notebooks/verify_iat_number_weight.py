
import pandas as pd

train_path = "dataset/raw/CICIOT23/train/train.csv"

feature_pairs = [
    ("IAT", "Number"),
    ("IAT", "Weight"),
    ("Number", "Weight")
]

chunks = pd.read_csv(train_path, chunksize=100000)

pair_differences = {
    pair: 0 for pair in feature_pairs
}

total_records = 0

for chunk in chunks:

    total_records += len(chunk)

    for x, y in feature_pairs:

        different = chunk[x] != chunk[y]

        pair_differences[(x, y)] += different.sum()


print("IAT, NUMBER AND WEIGHT ANALYSIS")
print("Total records:", total_records)

for pair, count in pair_differences.items():

    print(
        pair[0], "-", pair[1],
        "| Different records:", count,
        "| Identical:", count == 0
    )
