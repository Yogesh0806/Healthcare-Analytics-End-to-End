"""
Healthcare Analytics End-to-End
Step 6: Business Analysis
"""

import pandas as pd
from pathlib import Path

# Paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_DIR = BASE_DIR / "Dataset"

INPUT_FILE = DATASET_DIR / "feature_engineered_healthcare_dataset.csv"

# Load dataset
df = pd.read_csv(INPUT_FILE)

print("=" * 60)
print("HEALTHCARE BUSINESS ANALYSIS")
print("=" * 60)

# 1. Most common medical conditions
print("\n1. TOP 10 MEDICAL CONDITIONS")

conditions = df["Medical Condition"].value_counts().head(10)
print(conditions)

# 2. Average billing by admission type
print("\n2. AVERAGE BILLING BY ADMISSION TYPE")

billing = df.groupby("Admission Type")["Billing Amount"].mean()
print(billing.sort_values(ascending=False).round(2))

# 3. Admissions by age group
print("\n3. ADMISSIONS BY AGE GROUP")

age_analysis = df["Age Group"].value_counts().sort_index()
print(age_analysis)

# 4. Average length of stay by medical condition
print("\n4. AVERAGE LENGTH OF STAY BY CONDITION")

stay_analysis = (
    df.groupby("Medical Condition")["Length of Stay"]
    .mean()
    .sort_values(ascending=False)
)

print(stay_analysis.round(2))


# 5. Yearly admission trend
print("\n5. YEARLY ADMISSION TREND")

yearly_admissions = df["Admission Year"].value_counts().sort_index()
print(yearly_admissions)

# 6. Monthly admission trend
print("\n6. MONTHLY ADMISSION TREND")

monthly_admissions = (
    df.groupby("Admission Month Number")
    .size()
    .sort_index()
)

print(monthly_admissions)


print("\n" + "=" * 60)
print("BUSINESS ANALYSIS COMPLETED")
print("=" * 60)