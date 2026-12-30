import pandas as pd

datasets = {
    "Training": "dataset/raw/CICIOT23/train/train.csv",
    "Validation": "dataset/raw/CICIOT23/validation/validation.csv",
    "Test": "dataset/raw/CICIOT23/test/test.csv"
}

features_to_check = ["Telnet", "IRC"]

for dataset_name, file_path in datasets.items():

    chunks = pd.read_csv(file_path, chunksize=100000)

    feature_min = {feature: float("inf") for feature in features_to_check}
    feature_max = {feature: float("-inf") for feature in features_to_check}

    for chunk in chunks:
        for feature in features_to_check:

            current_min = chunk[feature].min()
            current_max = chunk[feature].max()

            feature_min[feature] = min(feature_min[feature], current_min)
            feature_max[feature] = max(feature_max[feature], current_max)

    print("\nDataset:", dataset_name)

    for feature in features_to_check:
        print(
            feature,
            "Minimum:", feature_min[feature],
            "Maximum:", feature_max[feature]
        )