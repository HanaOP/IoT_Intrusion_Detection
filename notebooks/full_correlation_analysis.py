
import pandas as pd

train_path = "dataset/raw/CICIOT23/train/train.csv"

# Features to investigate
feature_pairs = [
    ("Rate", "Srate"),
    ("fin_flag_number", "rst_flag_number"),
    ("fin_flag_number", "ack_count"),
    ("fin_flag_number", "fin_count"),
    ("rst_flag_number", "ack_count"),
    ("rst_flag_number", "fin_count"),
    ("ack_count", "fin_count"),
    ("Tot sum", "AVG"),
    ("Tot sum", "Magnitue"),
    ("Max", "Std"),
    ("Max", "Radius"),
    ("AVG", "Tot size"),
    ("AVG", "Magnitue"),
    ("Std", "Radius"),
    ("Tot size", "Magnitue"),
    ("IAT", "Number"),
    ("IAT", "Weight"),
    ("Number", "Weight")
]

# Store the correlation-related sums
pair_stats = {}

for pair in feature_pairs:
    pair_stats[pair] = {
        "count": 0,
        "sum_x": 0,
        "sum_y": 0,
        "sum_x2": 0,
        "sum_y2": 0,
        "sum_xy": 0
    }

# Read the dataset in chunks
chunks = pd.read_csv(train_path, chunksize=100000)

for chunk in chunks:

    for x, y in feature_pairs:

        stats = pair_stats[(x, y)]

        stats["count"] += len(chunk)
        stats["sum_x"] += chunk[x].sum()
        stats["sum_y"] += chunk[y].sum()
        stats["sum_x2"] += (chunk[x] ** 2).sum()
        stats["sum_y2"] += (chunk[y] ** 2).sum()
        stats["sum_xy"] += (chunk[x] * chunk[y]).sum()

print("\nFULL TRAINING DATASET CORRELATION")

for (x, y), stats in pair_stats.items():

    n = stats["count"]

    numerator = (
        n * stats["sum_xy"]
        - stats["sum_x"] * stats["sum_y"]
    )

    denominator_x = (
        n * stats["sum_x2"] - stats["sum_x"] ** 2
    )

    denominator_y = (
        n * stats["sum_y2"] - stats["sum_y"] ** 2
    )

    denominator = (denominator_x * denominator_y) ** 0.5

    if denominator == 0:
        correlation = float("nan")
    else:
        correlation = numerator / denominator

    print(
        f"{x} - {y}: {correlation:.6f}"
    )
