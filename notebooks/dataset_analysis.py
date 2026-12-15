import csv

files = {
    "Train": "dataset/raw/CICIOT23/train/train.csv",
    "Validation": "dataset/raw/CICIOT23/validation/validation.csv",
    "Test": "dataset/raw/CICIOT23/test/test.csv"
}

for name, path in files.items():
    with open(path, "r", newline="") as file:
        reader = csv.reader(file)
        next(reader)
        count = sum(1 for row in reader)

    print(name, "records:", count)