
import pandas as pd

train_path = "dataset/raw/CICIOT23/train/train.csv"

chunks = pd.read_csv(train_path, chunksize=100000)

same_ratio_count = 0
different_ratio_count = 0

for chunk in chunks:

    # Ignore records where Std is zero
    valid_records = chunk[chunk["Std"] != 0]

    ratio = valid_records["Radius"] / valid_records["Std"]

    # Check whether the ratio is approximately constant at 1
    same_ratio_count += (abs(ratio - 1) < 1e-9).sum()

    different_ratio_count += (abs(ratio - 1) >= 1e-9).sum()

print("STD AND RADIUS RELATIONSHIP")

print("Records with ratio approximately 1:", same_ratio_count)

print("Records with different ratio:", different_ratio_count)
