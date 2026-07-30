import pandas as pd

# Load dataset
df = pd.read_csv("train.csv")

# ======================================
# Dataset Information
# ======================================
print("========== Dataset Information ==========")
df.info()

# ======================================
# Missing Values Before Cleaning
# ======================================
print("\n========== Missing Values Before Cleaning ==========")
print(df.isnull().sum())

# ======================================
# Data Types Before Cleaning
# ======================================
print("\n========== Data Types Before Cleaning ==========")
print(df.dtypes)

# ======================================
# Duplicate Rows Before Cleaning
# ======================================
print("\nDuplicate Rows Before Cleaning:", df.duplicated().sum())

# ======================================
# Data Cleaning
# ======================================

# Remove duplicate rows
df.drop_duplicates(inplace=True)

# Fill missing values in Postal Code with median
df["Postal Code"] = df["Postal Code"].fillna(df["Postal Code"].median())

# Convert date columns to datetime
df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True, errors="coerce")
df["Ship Date"] = pd.to_datetime(df["Ship Date"], dayfirst=True, errors="coerce")

# Rename column names
df.columns = (
    df.columns.str.strip()
              .str.lower()
              .str.replace(" ", "_")
              .str.replace("-", "_")
)

# ======================================
# Missing Values After Cleaning
# ======================================
print("\n========== Missing Values After Cleaning ==========")
print(df.isnull().sum())

# ======================================
# Data Types After Cleaning
# ======================================
print("\n========== Data Types After Cleaning ==========")
print(df.dtypes)

# ======================================
# Duplicate Rows After Cleaning
# ======================================
print("\nDuplicate Rows After Cleaning:", df.duplicated().sum())

# ======================================
# Save Cleaned Dataset
# ======================================
df.to_csv("cleaned_dataset.csv", index=False)

print("\n==========================================")
print("Data Cleaning Completed Successfully!")
print("Cleaned dataset saved as 'cleaned_dataset.csv'")
print("==========================================")