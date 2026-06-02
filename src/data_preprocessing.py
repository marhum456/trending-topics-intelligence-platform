import pandas as pd
from pathlib import Path


# File paths
RAW_DATA_PATH = Path("data/raw/GlobalWarming_dataset.csv")
PROCESSED_DATA_PATH = Path("data/processed/cleaned_data.csv")


def load_data(filepath):
    """
    Load dataset from Excel file
    """
    df = pd.read_excel(filepath)
    return df


def validate_columns(df):
    """
    Ensure required columns exist
    """
    required_columns = ["tweet", "existence", "existence_confidence"]

    missing = [col for col in required_columns if col not in df.columns]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    print("✅ All required columns found")


def clean_data(df):
    """
    Basic cleaning
    """

    # Remove missing values
    df = df.dropna(subset=["tweet", "existence"])

    # Remove duplicate tweets
    df = df.drop_duplicates(subset=["tweet"])

    # Convert tweet column to string
    df["tweet"] = df["tweet"].astype(str)

    # Lowercase text
    df["tweet"] = df["tweet"].str.lower()

    print(f"✅ Cleaned dataset shape: {df.shape}")

    return df


def save_processed_data(df, filepath):
    """
    Save cleaned dataset
    """
    filepath.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(filepath, index=False)

    print(f"✅ Processed data saved to: {filepath}")


def main():

    print("📥 Loading dataset...")

    df = load_data(RAW_DATA_PATH)

    print(f"Original Shape: {df.shape}")

    validate_columns(df)

    df = clean_data(df)

    save_processed_data(df, PROCESSED_DATA_PATH)

    print("🎉 Data preprocessing completed successfully!")


if __name__ == "__main__":
    main()