
import pandas as pd

datasets = {
    "Training": "dataset/raw/CICIOT23/train/train.csv",
    "Validation": "dataset/raw/CICIOT23/validation/validation.csv",
    "Test": "dataset/raw/CICIOT23/test/test.csv"
}

for dataset_name, file_path in datasets.items():

    chunks = pd.read_csv(file_path, chunksize=100000)

    same_count = 0
    different_count = 0

    for chunk in chunks:

        same_values = chunk["IPv"] == chunk["LLC"]

        same_count += same_values.sum()
        different_count += (~same_values).sum()

    total_records = same_count + different_count

    print("\nDataset:", dataset_name)
    print("Same values:", same_count)
    print("Different values:", different_count)
    print("Percentage identical:", (same_count / total_records) * 100)
