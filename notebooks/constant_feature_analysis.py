
import pandas as pd

train_path = "dataset/raw/CICIOT23/train/train.csv"

chunks = pd.read_csv(train_path, chunksize=100000)

feature_min = {}
feature_max = {}

for chunk in chunks:

    numerical_data = chunk.select_dtypes(include="number")

    for column in numerical_data.columns:

        current_min = numerical_data[column].min()
        current_max = numerical_data[column].max()

        if column not in feature_min:
            feature_min[column] = current_min
            feature_max[column] = current_max

        else:
            feature_min[column] = min(
                feature_min[column], current_min
            )

            feature_max[column] = max(
                feature_max[column], current_max
            )


print("CONSTANT FEATURE ANALYSIS")

constant_features = []

for column in feature_min:

    if feature_min[column] == feature_max[column]:

        constant_features.append(column)

print("Constant features:", constant_features)
print("Total constant features:", len(constant_features))
