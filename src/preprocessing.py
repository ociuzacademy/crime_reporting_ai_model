import pandas as pd


def load_data(path):
    df = pd.read_csv(path)
    return df


def clean_data(df):
    # Remove duplicate rows
    df = df.drop_duplicates()

    # Remove rows where target is missing
    df = df.dropna(subset=["priority"])

    # Fill missing complaint text
    df["complaint_text"] = df["complaint_text"].fillna("")

    return df


if __name__ == "__main__":

    path = "dataset/crime_priority_dataset.csv"

    df = load_data(path)
    df = clean_data(df)

    print("Dataset shape:", df.shape)
    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nPriority distribution:")
    print(df["priority"].value_counts())