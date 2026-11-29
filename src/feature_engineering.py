"""
Healthcare Analytics End-to-End
Step 5: Feature Engineering

Purpose:
Create additional analytical features from the cleaned
healthcare dataset for EDA and Power BI.
"""
import pandas as pd
from pathlib import Path


# ==========================================================
# 1. PROJECT PATHS
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATASET_DIR = BASE_DIR / "Dataset"

INPUT_FILE = DATASET_DIR / "cleaned_healthcare_dataset.csv"

OUTPUT_FILE = DATASET_DIR / "feature_engineered_healthcare_dataset.csv"


# ==========================================================
# 2. LOAD DATASET
# ==========================================================

df = pd.read_csv(INPUT_FILE)

print("=" * 60)
print("FEATURE ENGINEERING")
print("=" * 60)

print(f"Dataset loaded successfully: {df.shape}")

# ==========================================================
# 3. CONVERT DATE COLUMNS
# ==========================================================

df["Date of Admission"] = pd.to_datetime(
    df["Date of Admission"],
    errors="coerce"
)

df["Discharge Date"] = pd.to_datetime(
    df["Discharge Date"],
    errors="coerce"
)


# ==========================================================
# 4. LENGTH OF STAY
# ==========================================================

df["Length of Stay"] = (
    df["Discharge Date"] - df["Date of Admission"]
).dt.days

print("\nLength of Stay created successfully.")


# ==========================================================
# 5. AGE GROUP
# ==========================================================

age_bins = [0, 17, 29, 44, 59, 74, 120]

age_labels = [
    "0-17",
    "18-29",
    "30-44",
    "45-59",
    "60-74",
    "75+"
]

df["Age Group"] = pd.cut(
    df["Age"],
    bins=age_bins,
    labels=age_labels,
    include_lowest=True
)

print("Age Group created successfully.")

# ==========================================================
# 6. BILLING CATEGORY
# ==========================================================

billing_percentile = df["Billing Amount"].rank(
    method="average",
    pct=True
)

df["Billing Category"] = pd.cut(
    billing_percentile,
    bins=[0, 1/3, 2/3, 1],
    labels=["Low", "Medium", "High"],
    include_lowest=True
)

print("Billing Category created successfully.")


# ==========================================================
# 7. ADMISSION YEAR
# ==========================================================

df["Admission Year"] = df["Date of Admission"].dt.year


# ==========================================================
# 8. ADMISSION MONTH
# ==========================================================

df["Admission Month"] = df["Date of Admission"].dt.month_name()

df["Admission Month Number"] = df["Date of Admission"].dt.month


# ==========================================================
# 9. ADMISSION QUARTER
# ==========================================================

df["Admission Quarter"] = (
    df["Date of Admission"].dt.quarter
    .map(lambda x: f"Q{x}" if pd.notna(x) else None)
)

# ==========================================================
# 10. ADMISSION DAY
# ==========================================================

df["Admission Day"] = df["Date of Admission"].dt.day_name()


# ==========================================================
# 11. WEEKEND ADMISSION
# ==========================================================

df["Weekend Admission"] = df["Date of Admission"].dt.dayofweek >= 5

df["Weekend Admission"] = df["Weekend Admission"].map(
    {
        True: "Weekend",
        False: "Weekday"
    }
)


# ==========================================================
# 12. STAY CATEGORY
# ==========================================================

df["Stay Category"] = pd.cut(
    df["Length of Stay"],
    bins=[-1, 3, 7, float("inf")],
    labels=["Short Stay", "Medium Stay", "Long Stay"]
)

# ==========================================================
# 13. VALIDATION
# ==========================================================

print("\n" + "=" * 60)
print("FEATURE ENGINEERING VALIDATION")
print("=" * 60)

new_features = [
    "Length of Stay",
    "Age Group",
    "Billing Category",
    "Admission Year",
    "Admission Month",
    "Admission Month Number",
    "Admission Quarter",
    "Admission Day",
    "Weekend Admission",
    "Stay Category"
]

print("\nNew Features:")
print(df[new_features].head())


print("\nMissing Values in New Features:")
print(df[new_features].isnull().sum())


print("\nFeature Distributions:")

for column in new_features:
    print(f"\n{column}")
    print(df[column].value_counts(dropna=False))


# ==========================================================
# 14. EXPORT DATASET
# ==========================================================

df.to_csv(OUTPUT_FILE, index=False)

print(f"Final Dataset Shape: {df.shape}")
print(f"File Saved At: {OUTPUT_FILE}")


print("\n" + "=" * 60)
print("FEATURE ENGINEERING COMPLETED")
print("=" * 60)