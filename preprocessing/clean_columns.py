import pandas as pd
from pathlib import Path

datasets = {
    "train": "dataset/raw/CICIOT23/train/train.csv",
    "validation": "dataset/raw/CICIOT23/validation/validation.csv",
    "test": "dataset/raw/CICIOT23/test/test.csv"
}

output_dir = Path("dataset/processed")
output_dir.mkdir(parents=True, exist_ok=True)

drop_columns = ["Telnet", "IRC", "LLC", "Srate"]

for split, path in datasets.items():
    print(f"\nProcessing {split}...")

    output = output_dir / f"{split}_clean.csv"

    for i, chunk in enumerate(pd.read_csv(path, chunksize=100000)):
        chunk = chunk.drop(columns=drop_columns)

        chunk.to_csv(
            output,
            mode="w" if i == 0 else "a",
            header=(i == 0),
            index=False
        )

    print(f"Saved: {output}")

print("\nColumn cleaning completed.")