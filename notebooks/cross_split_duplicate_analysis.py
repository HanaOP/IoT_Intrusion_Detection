
import pandas as pd
import sqlite3
from pathlib import Path

# --------------------------------------------------
# 1. Dataset paths
# --------------------------------------------------

datasets = {
    "train": "dataset/raw/CICIOT23/train/train.csv",
    "validation": "dataset/raw/CICIOT23/validation/validation.csv",
    "test": "dataset/raw/CICIOT23/test/test.csv"
}

db_path = Path("results/cross_split_duplicates.db")

# Remove previous analysis database
if db_path.exists():
    db_path.unlink()

conn = sqlite3.connect(db_path)

# --------------------------------------------------
# 2. Create database table
# --------------------------------------------------

conn.execute("""
    CREATE TABLE row_hashes (
        hash_value TEXT,
        split TEXT,
        occurrences INTEGER,
        PRIMARY KEY (hash_value, split)
    )
""")

# --------------------------------------------------
# 3. Process each dataset
# --------------------------------------------------

for split_name, file_path in datasets.items():

    print(f"\nProcessing {split_name} dataset...")

    chunks = pd.read_csv(
        file_path,
        chunksize=100000
    )

    total_rows = 0
    chunk_number = 0

    for chunk in chunks:

        chunk_number += 1
        total_rows += len(chunk)

        # Generate fingerprints using all columns,
        # including the label column
        hashes = pd.util.hash_pandas_object(
            chunk,
            index=False
        )

        # Count fingerprints in the current chunk
        counts = hashes.value_counts()

        records = [
            (str(hash_value), split_name, int(count))
            for hash_value, count in counts.items()
        ]

        # Store and combine counts across chunks
        conn.executemany("""
            INSERT INTO row_hashes
            (hash_value, split, occurrences)
            VALUES (?, ?, ?)
            ON CONFLICT(hash_value, split)
            DO UPDATE SET occurrences =
                occurrences + excluded.occurrences
        """, records)

        conn.commit()

        print(
            f"{split_name} - Chunk {chunk_number} "
            f"| Rows processed: {total_rows}"
        )

    print(f"Total {split_name} records: {total_rows}")


# --------------------------------------------------
# 4. Compare Train vs Validation
# --------------------------------------------------

train_validation = conn.execute("""
    SELECT COUNT(*)
    FROM row_hashes AS t
    INNER JOIN row_hashes AS v
    ON t.hash_value = v.hash_value
    WHERE t.split = 'train'
    AND v.split = 'validation'
""").fetchone()[0]


# --------------------------------------------------
# 5. Compare Train vs Test
# --------------------------------------------------

train_test = conn.execute("""
    SELECT COUNT(*)
    FROM row_hashes AS t
    INNER JOIN row_hashes AS v
    ON t.hash_value = v.hash_value
    WHERE t.split = 'train'
    AND v.split = 'test'
""").fetchone()[0]


# --------------------------------------------------
# 6. Compare Validation vs Test
# --------------------------------------------------

validation_test = conn.execute("""
    SELECT COUNT(*)
    FROM row_hashes AS v
    INNER JOIN row_hashes AS t
    ON v.hash_value = t.hash_value
    WHERE v.split = 'validation'
    AND t.split = 'test'
""").fetchone()[0]


# --------------------------------------------------
# 7. Find fingerprints appearing in all 3 splits
# --------------------------------------------------

all_three = conn.execute("""
    SELECT COUNT(*)
    FROM row_hashes AS t
    INNER JOIN row_hashes AS v
        ON t.hash_value = v.hash_value
    INNER JOIN row_hashes AS te
        ON t.hash_value = te.hash_value
    WHERE t.split = 'train'
    AND v.split = 'validation'
    AND te.split = 'test'
""").fetchone()[0]


# --------------------------------------------------
# 8. Display results
# --------------------------------------------------

print("\n========== CROSS-SPLIT DUPLICATE ANALYSIS ==========")

print(
    "Train vs Validation potential matches:",
    train_validation
)

print(
    "Train vs Test potential matches:",
    train_test
)

print(
    "Validation vs Test potential matches:",
    validation_test
)

print(
    "Fingerprints present in all three splits:",
    all_three
)

print("===================================================")


# --------------------------------------------------
# 9. Save comparison results
# --------------------------------------------------

results = pd.DataFrame({
    "Comparison": [
        "Train vs Validation",
        "Train vs Test",
        "Validation vs Test",
        "Present in all three splits"
    ],
    "Potential_Matching_Fingerprints": [
        train_validation,
        train_test,
        validation_test,
        all_three
    ]
})

output_path = "results/cross_split_duplicate_results.csv"

results.to_csv(output_path, index=False)

print("\nResults saved to:", output_path)

conn.close()

print("\nCross-split analysis completed.")
