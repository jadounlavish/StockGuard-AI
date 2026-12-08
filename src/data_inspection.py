
import pandas as pd
from pathlib import Path

# Project folder location
BASE_DIR = Path(__file__).resolve().parent.parent

# Dataset location
DATA_FILE = BASE_DIR / "data" / "raw" / "train.csv"

# Read dataset
df = pd.read_csv(DATA_FILE)

print("\n===== STOCKGUARD AI =====")

# First 5 records
print("\n1. First 5 Records:")
print(df.head())

# Total rows and columns
print("\n2. Dataset Shape:")
print(df.shape)

# Column names
print("\n3. Column Names:")
print(df.columns.tolist())

# Data information
print("\n4. Dataset Information:")
df.info()

# Missing values
print("\n5. Missing Values:")
print(df.isnull().sum())

# Duplicate records
print("\n6. Duplicate Records:")
print(df.duplicated().sum())

print("\n===== INSPECTION COMPLETED =====")
