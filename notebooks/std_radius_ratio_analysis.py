
import pandas as pd

train_path = "dataset/raw/CICIOT23/train/train.csv"

chunks = pd.read_csv(train_path, chunksize=100000)

minimum_ratio = float("inf")
maximum_ratio = float("-inf")

valid_records_count = 0
zero_std_count = 0

for chunk in chunks:

    valid_records = chunk[chunk["Std"] != 0]

    zero_std_count += (chunk["Std"] == 0).sum()

    if len(valid_records) > 0:

        ratio = valid_records["Radius"] / valid_records["Std"]

        minimum_ratio = min(minimum_ratio, ratio.min())
        maximum_ratio = max(maximum_ratio, ratio.max())

        valid_records_count += len(valid_records)

print("STD AND RADIUS RATIO ANALYSIS")

print("Minimum ratio:", minimum_ratio)
print("Maximum ratio:", maximum_ratio)

print("Valid records:", valid_records_count)
print("Records where Std = 0:", zero_std_count)
