
import pandas as pd

train_path = "dataset/raw/CICIOT23/train/train.csv"

features_to_check = ["IPv", "LLC"]

value_counts = {
    feature: {}
    for feature in features_to_check
}

chunks = pd.read_csv(train_path, chunksize=100000)

for chunk in chunks:

    for feature in features_to_check:

        counts = chunk[feature].value_counts()

        for value, count in counts.items():

            if value in value_counts[feature]:
                value_counts[feature][value] += count
            else:
                value_counts[feature][value] = count


print("NEAR-CONSTANT FEATURE ANALYSIS")

total_records = 5491971

for feature in features_to_check:

    print("\nFeature:", feature)

    for value, count in sorted(value_counts[feature].items()):

        percentage = (count / total_records) * 100

        print(
            "Value:", value,
            "Count:", count,
            "Percentage:", round(percentage, 4), "%"
        )
