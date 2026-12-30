
import pandas as pd
import sqlite3
from pathlib import Path

# ----------------------------------------
# 1. Dataset and database paths
# ----------------------------------------

train_path = "dataset/raw/CICIOT23/train/train.csv"
db_path = Path("results/classwise_duplicates.db")

if db_path.exists():
    db_path.unlink()

conn = sqlite3.connect(db_path)

# ----------------------------------------
# 2. Create database table
# ----------------------------------------

conn.execute("""
    CREATE TABLE duplicate_counts (
        hash_value TEXT,
        label TEXT,
        occurrences INTEGER,
        PRIMARY KEY (hash_value, label)
    )
""")

# ----------------------------------------
# 3. Read training dataset in chunks
# ----------------------------------------

chunks = pd.read_csv(train_path, chunksize=100000)

total_rows = 0
chunk_number = 0

print("Starting class-wise duplicate analysis...")

# ----------------------------------------
# 4. Generate row fingerprints
# ----------------------------------------

for chunk in chunks:

    chunk_number += 1
    total_rows += len(chunk)

    # Generate a fingerprint for every complete row
    hashes = pd.util.hash_pandas_object(
        chunk,
        index=False
    )

    # Combine fingerprints with their class labels
    temp = pd.DataFrame({
        "hash_value": hashes.astype(str),
        "label": chunk["label"].values
    })

    # Count occurrences of each fingerprint in each class
    grouped = (
        temp.groupby(["hash_value", "label"])
        .size()
        .reset_index(name="occurrences")
    )

    records = [
        (row.hash_value, row.label, int(row.occurrences))
        for row in grouped.itertuples(index=False)
    ]

    # Accumulate counts across chunks
    conn.executemany("""
        INSERT INTO duplicate_counts
        (hash_value, label, occurrences)
        VALUES (?, ?, ?)
        ON CONFLICT(hash_value, label)
        DO UPDATE SET occurrences =
            occurrences + excluded.occurrences
    """, records)

    conn.commit()

    print(
        f"Chunk {chunk_number} completed | "
        f"Rows processed: {total_rows}"
    )

# ----------------------------------------
# 5. Calculate class-wise duplicate counts
# ----------------------------------------

query = """
    SELECT
        label,
        SUM(occurrences) AS total_records,
        SUM(
            CASE
                WHEN occurrences > 1
                THEN occurrences - 1
                ELSE 0
            END
        ) AS potential_duplicates
    FROM duplicate_counts
    GROUP BY label
    ORDER BY potential_duplicates DESC
"""

results = pd.read_sql_query(query, conn)

# ----------------------------------------
# 6. Calculate duplicate percentages
# ----------------------------------------

results["duplicate_percentage"] = (
    results["potential_duplicates"]
    / results["total_records"]
) * 100

results["records_after_hypothetical_removal"] = (
    results["total_records"]
    - results["potential_duplicates"]
)

# ----------------------------------------
# 7. Display results
# ----------------------------------------

print("\n========== CLASS-WISE DUPLICATE ANALYSIS ==========")

print(results.to_string(index=False))

print("\nTotal classes:", len(results))
print("Total records:", results["total_records"].sum())
print(
    "Potential duplicate records:",
    results["potential_duplicates"].sum()
)

print(
    "Total unique fingerprints:",
    conn.execute(
        "SELECT COUNT(*) FROM duplicate_counts"
    ).fetchone()[0]
)

# ----------------------------------------
# 8. Save results
# ----------------------------------------

output_path = "results/classwise_duplicate_statistics.csv"

results.to_csv(output_path, index=False)

print("\nResults saved to:", output_path)

conn.close()

print("\nAnalysis completed.")
