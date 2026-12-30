
import pandas as pd
import sqlite3
from pathlib import Path

datasets = {
    "train": "dataset/raw/CICIOT23/train/train.csv",
    "validation": "dataset/raw/CICIOT23/validation/validation.csv",
    "test": "dataset/raw/CICIOT23/test/test.csv"
}

db_path = Path("results/feature_label_conflicts.db")

if db_path.exists():
    db_path.unlink()

conn = sqlite3.connect(db_path)

conn.execute("""
CREATE TABLE records (
    fingerprint TEXT,
    split TEXT,
    label TEXT,
    occurrences INTEGER,
    PRIMARY KEY (fingerprint, split, label)
)
""")

for split, path in datasets.items():

    print(f"\nProcessing {split}...")

    for chunk in pd.read_csv(path, chunksize=100000):

        label_col = chunk.columns[-1]
        features = chunk.drop(columns=[label_col])

        hashes = pd.util.hash_pandas_object(
            features, index=False
        )

        temp = pd.DataFrame({
            "fingerprint": hashes.astype(str),
            "label": chunk[label_col].astype(str)
        })

        counts = temp.groupby(
            ["fingerprint", "label"]
        ).size().reset_index(name="occurrences")

        conn.executemany("""
        INSERT INTO records
        VALUES (?, ?, ?, ?)
        ON CONFLICT(fingerprint, split, label)
        DO UPDATE SET occurrences =
            occurrences + excluded.occurrences
        """, [
            (r.fingerprint, split, r.label, int(r.occurrences))
            for r in counts.itertuples(index=False)
        ])

        conn.commit()

    print(f"{split} completed.")

# Find matching features with different labels across splits
query = """
SELECT DISTINCT
    a.fingerprint,
    a.split AS split_1,
    a.label AS label_1,
    b.split AS split_2,
    b.label AS label_2
FROM records a
JOIN records b
    ON a.fingerprint = b.fingerprint
WHERE a.split < b.split
AND a.label != b.label
"""

results = pd.read_sql_query(query, conn)

output = "results/feature_label_conflicts.csv"
results.to_csv(output, index=False)

print("\n========== RESULTS ==========")
print("Feature-label conflict matches:", len(results))
print("Saved to:", output)

conn.close()
