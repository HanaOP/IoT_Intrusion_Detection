
import pandas as pd

datasets = {
    "Training": "dataset/raw/CICIOT23/train/train.csv",
    "Validation": "dataset/raw/CICIOT23/validation/validation.csv",
    "Test": "dataset/raw/CICIOT23/test/test.csv"
}

for name, path in datasets.items():

    chunks = pd.read_csv(path, chunksize=100000)

    total_records = 0
    different_records = 0

    for chunk in chunks:

        differences = chunk["Rate"] != chunk["Srate"]

        different_records += differences.sum()
        total_records += len(chunk)

    print("\n", name)
    print("Total records:", total_records)
    print("Different records:", different_records)
    print("Identical:", different_records == 0)
