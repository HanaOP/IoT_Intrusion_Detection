import pandas as pd

train_path = "dataset/raw/CICIOT23/train/train.csv"

chunks = pd.read_csv(train_path, chunksize=100000)

class_counts = {}

for chunk in chunks:

    selected_records = chunk[chunk["IPv"] == 0]

    counts = selected_records["label"].value_counts()

    for label, count in counts.items():

        if label in class_counts:
            class_counts[label] += count
        else:
            class_counts[label] = count

print("CLASS DISTRIBUTION WHERE IPv = 0")

for label, count in class_counts.items():
    print(label, ":", count)

print("Total records:", sum(class_counts.values()))