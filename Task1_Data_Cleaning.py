# ApexPlanet Data Analytics Internship — Task 1
# Data Immersion & Wrangling
# Run in Google Colab after uploading ApexPlanet_DataAnalytics_Dataset.xlsx

import pandas as pd
import numpy as np

# 1. Load source file
df = pd.read_excel("ApexPlanet_DataAnalytics_Dataset.xlsx", sheet_name="Sales_Dataset")
print("Shape:", df.shape)
print(df.head())
print(df.info())

# 2. Data dictionary (column descriptions are saved separately in the deliverable workbook)
print("Columns:", df.columns.tolist())

# 3. Data quality assessment
print("\\nMissing values:")
print(df.isna().sum())
print("\\nComplete duplicate rows:", df.duplicated().sum())
print("\\nRows with repeated Order_ID:", df["Order_ID"].duplicated(keep=False).sum())

# 4. Validate dates and numeric fields
date_check = pd.to_datetime(df["Order_Date"], errors="coerce")
print("\\nUnparseable dates:", date_check.isna().sum())
print("Invalid ages (<0 or >100):", ((df["Age"] < 0) | (df["Age"] > 100)).sum())
print("Non-positive quantities:", (df["Quantity"] <= 0).sum())
print("Non-positive unit prices:", (df["Unit_Price"] <= 0).sum())
sales_mismatch = ((df["Total_Sales"] - df["Quantity"] * df["Unit_Price"]).abs() > 0.01)
print("Sales calculation mismatches:", sales_mismatch.sum())

# 5. IQR outlier check (flags are reviewed, not automatically deleted)
for col in ["Age", "Quantity", "Unit_Price", "Total_Sales"]:
    values = df[col].dropna()
    q1, q3 = values.quantile([0.25, 0.75])
    iqr = q3 - q1
    lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    flags = ((values < lower) | (values > upper)).sum()
    print(f"{col}: lower={lower:.2f}, upper={upper:.2f}, flagged={flags}")

# 6. Clean data
clean = df.copy()
for col in clean.select_dtypes(include="object").columns:
    clean[col] = clean[col].astype("string").str.strip()

clean["Order_Date"] = pd.to_datetime(clean["Order_Date"], errors="coerce")

# Median imputation for missing Age; the source median is 41
age_median = clean["Age"].median()
clean["Age"] = clean["Age"].fillna(age_median).astype("Int64")

# Missing city is unknown; do not guess the city
clean["City"] = clean["City"].fillna("Unknown")

# The source Order_ID is repeated, so create a unique row-level record key.
# Do not delete these records: repeated Order_IDs may represent data-quality issues.
clean.insert(0, "Record_ID", [f"REC{i:04d}" for i in range(1, len(clean) + 1)])

# Verify and standardize the derived sales amount
clean["Total_Sales"] = (clean["Quantity"] * clean["Unit_Price"]).round(2)

# 7. Final validation
print("\\nCleaned shape:", clean.shape)
print("Missing values after cleaning:")
print(clean.isna().sum())
print("Complete duplicate rows after cleaning:", clean.duplicated().sum())

# 8. Export cleaned data
clean.to_csv("Task1_Cleaned_Sales_Dataset.csv", index=False)
clean.to_excel("Task1_Cleaned_Sales_Dataset.xlsx", index=False)
print("Saved cleaned CSV and Excel files.")
