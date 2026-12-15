import csv
from collections import Counter

file_path = "dataset/raw/CICIOT23/validation/validation.csv"

class_counts = Counter()

with open(file_path, "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        class_counts[row["label"]] += 1

print("Total number of classes:", len(class_counts))

print("\nClass distribution:")
for label, count in class_counts.most_common():
    print(label, ":", count)