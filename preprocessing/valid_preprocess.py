
import pandas as pd
import numpy as np

valid_path = "dataset/raw/CICIOT23/validation/validation.csv"

chunks = pd.read_csv(valid_path, chunksize=100000)

total_rows = 0
total_missing = 0
total_infinite = 0
total_duplicates = 0
class_counts = {}

for chunk in chunks:

    total_rows += len(chunk)

    total_missing += chunk.isnull().sum().sum()

    numerical_data = chunk.select_dtypes(include=np.number)
    total_infinite += np.isinf(numerical_data).sum().sum()

    total_duplicates += chunk.duplicated().sum()

    counts = chunk["label"].value_counts()

    for label, count in counts.items():
        class_counts[label] = class_counts.get(label, 0) + count

print("VALIDATION DATASET ANALYSIS")
print("Total records:", total_rows)
print("Missing values:", total_missing)
print("Infinite values:", total_infinite)
print("Duplicate rows within chunks:", total_duplicates)
print("Unique labels:", len(class_counts))

print("\nClass distribution:")
for label, count in class_counts.items():
    print(label, ":", count)
