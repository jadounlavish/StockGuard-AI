
import pandas as pd
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# File locations
INPUT_FILE = BASE_DIR / "data" / "raw" / "train.csv"
OUTPUT_FILE = BASE_DIR / "data" / "processed" / "sales_clean.csv"

# Load dataset
df = pd.read_csv(INPUT_FILE)

# Convert date column into datetime
df["date"] = pd.to_datetime(df["date"])

# Check date range
print("Starting Date:", df["date"].min())
print("Ending Date:", df["date"].max())

# Check unique stores and products
print("Total Stores:", df["store"].nunique())
print("Total Products:", df["item"].nunique())

# Check sales values
print("Minimum Sales:", df["sales"].min())
print("Maximum Sales:", df["sales"].max())

# Save cleaned dataset
df.to_csv(OUTPUT_FILE, index=False)

print("\nData Cleaning Completed!")
print("Cleaned file saved successfully.")
