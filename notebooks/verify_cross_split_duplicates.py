
import pandas as pd
import sqlite3
import json
from pathlib import Path

datasets = {
    "train": "dataset/raw/CICIOT23/train/train.csv",
    "validation": "dataset/raw/CICIOT23/validation/validation.csv",
    "test": "dataset/raw/CICIOT23/test/test.csv"
}

db_path = "results/cross_split_duplicates.db"
output_path = "results/verified_cross_split_duplicates.csv"

conn = sqlite3.connect(db_path)

# Get fingerprints appearing in at least two splits
matching_hashes = {
    row[0] for row in conn.execute("""
        SELECT hash_value
        FROM row_hashes
        GROUP BY hash_value
        HAVING COUNT(DISTINCT split) >= 2
    """)
}

print("Potential matching fingerprints:", len(matching_hashes))

# Store actual rows for verification
verified = {}

for split, file_path in datasets.items():

    print(f"\nChecking {split}...")

    for chunk in pd.read_csv(file_path, chunksize=100000):

        hashes = pd.util.hash_pandas_object(
            chunk, index=False
        )

        matching_indices = [
            i for i, h in enumerate(hashes)
            if str(h) in matching_hashes
        ]

        for i in matching_indices:

            hash_value = str(hashes.iloc[i])

            row_values = tuple(chunk.iloc[i].tolist())

            verified.setdefault(hash_value, {}).setdefault(
                split, []
            ).append(row_values)

    print(f"{split} checked.")

# Compare actual values across splits
results = []

for hash_value, split_rows in verified.items():

    splits = list(split_rows.keys())

    if len(splits) < 2:
        continue

    for i in range(len(splits)):
        for j in range(i + 1, len(splits)):

            split_a = splits[i]
            split_b = splits[j]

            for row_a in split_rows[split_a]:
                for row_b in split_rows[split_b]:

                    # Compare actual values, not just hashes
                    if row_a == row_b:
                        results.append({
                            "Hash": hash_value,
                            "Split_1": split_a,
                            "Split_2": split_b,
                            "Row": json.dumps(
                                row_a, default=str
                            )
                        })

output = pd.DataFrame(results)

output.to_csv(output_path, index=False)

print("\n========== VERIFICATION RESULTS ==========")
print("Verified matching row pairs:", len(output))
print("Saved to:", output_path)
print("==========================================")

conn.close()
