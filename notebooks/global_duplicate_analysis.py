
import pandas as pd
import sqlite3
from pathlib import Path

# ----------------------------------------
# 1. Dataset and database paths
# ----------------------------------------

train_path = "dataset/raw/CICIOT23/train/train.csv"
db_path = Path("results/duplicate_analysis.db")

# Start with a fresh analysis database
if db_path.exists():
    db_path.unlink()

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# ----------------------------------------
# 2. Create database table
# ----------------------------------------

cursor.execute("""
    CREATE TABLE row_hashes (
        hash_value TEXT PRIMARY KEY,
        occurrences INTEGER NOT NULL
    )
""")

# ----------------------------------------
# 3. Read dataset in chunks
# ----------------------------------------

chunks = pd.read_csv(
    train_path,
    chunksize=100000
)

total_rows = 0
chunk_number = 0

print("Starting global duplicate analysis...")

# ----------------------------------------
# 4. Generate and store row fingerprints
# ----------------------------------------

for chunk in chunks:

    chunk_number += 1
    total_rows += len(chunk)

    # Generate a fingerprint for each complete row
    hashes = pd.util.hash_pandas_object(
        chunk,
        index=False
    )

    # Count fingerprint occurrences in this chunk
    counts = hashes.value_counts()

    records = [
        (str(hash_value), int(count))
        for hash_value, count in counts.items()
    ]

    # Combine counts across all chunks
    cursor.executemany("""
        INSERT INTO row_hashes
        (hash_value, occurrences)
        VALUES (?, ?)
        ON CONFLICT(hash_value)
        DO UPDATE SET occurrences =
            occurrences + excluded.occurrences
    """, records)

    conn.commit()

    print(
        f"Chunk {chunk_number} completed | "
        f"Rows processed: {total_rows}"
    )

# ----------------------------------------
# 5. Calculate global duplicate candidates
# ----------------------------------------

cursor.execute("""
    SELECT COUNT(*)
    FROM row_hashes
""")

unique_hashes = cursor.fetchone()[0]

cursor.execute("""
    SELECT COUNT(*)
    FROM row_hashes
    WHERE occurrences > 1
""")

repeated_hashes = cursor.fetchone()[0]

duplicate_candidates = total_rows - unique_hashes

# ----------------------------------------
# 6. Display results
# ----------------------------------------

print("\n========== GLOBAL DUPLICATE ANALYSIS ==========")

print("Total records:", total_rows)
print("Unique row fingerprints:", unique_hashes)
print("Repeated fingerprints:", repeated_hashes)
print("Potential duplicate records:", duplicate_candidates)

print("===============================================")

conn.close()

print("Analysis completed.")
