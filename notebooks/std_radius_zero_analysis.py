
import pandas as pd

train_path = "dataset/raw/CICIOT23/train/train.csv"

chunks = pd.read_csv(train_path, chunksize=100000)

both_zero = 0
std_zero_radius_nonzero = 0
radius_zero_std_nonzero = 0

for chunk in chunks:

    both_zero += (
        (chunk["Std"] == 0) &
        (chunk["Radius"] == 0)
    ).sum()

    std_zero_radius_nonzero += (
        (chunk["Std"] == 0) &
        (chunk["Radius"] != 0)
    ).sum()

    radius_zero_std_nonzero += (
        (chunk["Radius"] == 0) &
        (chunk["Std"] != 0)
    ).sum()

print("STD AND RADIUS ZERO VALUE ANALYSIS")

print("Both are zero:", both_zero)

print("Std zero, Radius nonzero:", std_zero_radius_nonzero)

print("Radius zero, Std nonzero:", radius_zero_std_nonzero)
