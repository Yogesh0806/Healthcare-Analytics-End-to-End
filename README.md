# 🏥 Healthcare Analytics | Python EDA & Business Insights

**Turning 54,966 hospital admission records into meaningful healthcare insights using Python.**


![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge&logo=python&logoColor=white)
![Seaborn](https://img.shields.io/badge/Seaborn-4C72B0?style=for-the-badge&logo=python&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)


An end-to-end data analytics project focused on healthcare data profiling, data cleaning, exploratory data analysis, feature engineering, and business insight generation.

The project explores patient demographics, medical conditions, hospital admissions, billing patterns, and length of stay to identify trends and patterns within hospital records.

---

## 📌 Project Overview

Healthcare data contains valuable information about patient demographics, admission patterns, medical conditions, and hospital billing. Analyzing these records can help uncover operational patterns and support data-driven decision-making.

In this project, I worked with a healthcare dataset containing **55,500 records and 15 attributes**. I performed data quality assessment, removed duplicate records, standardized data types, conducted univariate and bivariate analysis, and engineered 10 additional analytical features.

The Python workflow resulted in a cleaned dataset of **54,966 records and 25 columns**, ready for further analysis and business intelligence reporting.

## 🎯 Project Objectives

- Assess the quality and structure of raw healthcare data.
- Clean and transform patient and hospital records.
- Analyze patient demographics and admission patterns.
- Explore relationships between medical conditions, billing, and admission types.
- Engineer analytical features such as age groups and length of stay.
- Extract measurable findings using Pandas.
- Prepare structured data for Power BI reporting.

## 🛠️ Tech Stack

| Tool / Technology | Application |
|---|---|
| Python | Data analysis and preprocessing |
| Pandas | Data cleaning, transformation, and aggregation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| VS Code | Development environment |
| Git & GitHub | Version control |

## 📂 Dataset

**Source:** [Healthcare Dataset – Kaggle](https://www.kaggle.com/datasets/prasad22/healthcare-dataset)

The dataset contains synthetic hospital admission records with 15 attributes covering:

- Patient information: Age, Gender, Blood Type
- Medical information: Medical Condition, Medication, Test Results
- Hospital information: Doctor, Hospital, Room Number
- Administrative information: Admission Type, Admission Date, Discharge Date
- Financial information: Billing Amount, Insurance Provider

| Dataset metric | Value |
|---|---:|
| Original records | 55,500 |
| Original columns | 15 |
| Duplicate records removed | 534 |
| Missing values in raw data | 0 |
| Final cleaned records | 54,966 |
| Engineered features added | 10 |
| Final dataset columns | 25 |

## ⚙️ Project Workflow

### 1. Data Understanding & Profiling

- Inspected dataset dimensions, column names, and data types.
- Identified numerical, categorical, and date attributes.
- Examined missing values and duplicate records.
- Reviewed initial distributions and data characteristics.

### 2. Data Cleaning & Preprocessing

Performed the following operations:

- Identified and removed 534 duplicate records.
- Converted admission and discharge columns into datetime format.
- Standardized text columns by removing unnecessary whitespace.
- Validated the processed dataset.
- Exported the cleaned data for further analysis.

**Result:** 54,966 records retained with no missing values.

### 3. Exploratory Data Analysis

Conducted two stages of exploratory analysis.

**Univariate Analysis**
- Patient age distribution
- Gender distribution
- Medical condition frequency
- Admission type distribution
- Hospital and doctor patient counts
- Billing amount distribution

**Bivariate Analysis**
- Age by gender
- Billing by medical condition
- Billing by admission type
- Billing by gender
- Hospital-wise billing
- Insurance provider versus billing
- Medical condition versus medication
- Medical condition versus test results
- Admission type versus test results
- Admission trends by month, weekday, and year

Generated and saved visualizations using Matplotlib and Seaborn.

### 4. Feature Engineering

Created 10 additional features to make the dataset more useful for analytical reporting.

| Feature | Description |
|---|---|
| Length of Stay | Number of days between admission and discharge |
| Age Group | Groups patients into six age brackets |
| Billing Category | Low, Medium, and High based on billing percentiles |
| Admission Year | Year extracted from admission date |
| Admission Month | Month name extracted from admission date |
| Admission Month Number | Numeric month for chronological sorting |
| Admission Quarter | Q1, Q2, Q3, or Q4 |
| Admission Day | Weekday name of admission |
| Weekend Admission | Weekday or Weekend classification |
| Stay Category | Short, Medium, or Long stay |

**Age groups:** 0–17, 18–29, 30–44, 45–59, 60–74, and 75+.

**Stay categories:** Short (0–3 days), Medium (4–7 days), and Long (8+ days).

**Billing categories:** Relative percentile-based groups, not fixed monetary thresholds.

### 5. Business Analysis

Used Pandas aggregations to investigate six business questions:

1. Which medical conditions have the highest number of patient records?
2. Which admission type has the highest average billing?
3. Which age group accounts for the most admissions?
4. Which medical conditions have the longest average hospital stays?
5. How do admissions vary across years?
6. Which months record the highest number of admissions?

---

## 📊 Key Business Insights

The following findings were obtained from the Python business analysis.

### 1. Medical Condition Distribution

| Medical Condition | Patient Records |
|---|---:|
| Arthritis | 9,218 |
| Diabetes | 9,216 |
| Hypertension | 9,151 |
| Obesity | 9,146 |
| Cancer | 9,140 |
| Asthma | 9,095 |

Arthritis recorded the highest frequency, closely followed by Diabetes. The six medical conditions have relatively similar representation in the dataset.

### 2. Admissions by Age Group

| Age Group | Admissions |
|---|---:|
| 0–17 | 116 |
| 18–29 | 9,489 |
| 30–44 | 12,132 |
| 45–59 | 12,281 |
| 60–74 | 12,048 |
| 75+ | 8,900 |

The **45–59 age group recorded the highest number of admissions**, with 12,281 records.

### 3. Average Billing by Admission Type

| Admission Type | Average Billing |
|---|---:|
| Elective | 25,612.14 |
| Urgent | 25,514.53 |
| Emergency | 25,505.33 |

Elective admissions recorded the highest average billing, although the differences between admission types were relatively small.

### 4. Average Length of Stay

| Medical Condition | Average Stay |
|---|---:|
| Asthma | 15.68 days |
| Arthritis | 15.50 days |
| Cancer | 15.50 days |
| Obesity | 15.45 days |
| Hypertension | 15.44 days |
| Diabetes | 15.43 days |

Asthma had the highest average length of stay at 15.68 days.

### 5. Admission Trends

- 2020 recorded the highest yearly admission count: **11,172**.
- August recorded the highest monthly admission count: **4,785**.
- February recorded the lowest monthly admission count: **4,210**.

The 2024 count is lower than previous years; its date coverage should be considered before interpreting it as a decline.

---

## 📈 Exploratory Data Visualizations

Selected visualizations generated during the Python EDA process:

### Patient Demographics

![Age Distribution](Images/age_disribution.png)

![Age by Gender](Images/age_by_gender.png)

### Billing Analysis

![Billing by Admission Type](Images/billing_by_admission_type.png)

![Hospital vs Billing](Images/hospital_vs_billing.png)

### Medical Analysis

![Condition vs Test Results](Images/condition_vs_test_results.png)

![Condition vs Medication](Images/condition_vs_medication.png)

### Admission Trends

![Monthly Admissions](Images/admissions_by_month.png)

![Yearly Admissions](Images/admissions_by_year.png)

All generated visualizations are available in the [`Images/`](Images/) directory.

---

## 📁 Repository Structure

```text
Healthcare-Analytics-End-to-End/
│
├── Dataset/
│   ├── healthcare_dataset.csv
│   ├── cleaned_healthcare_dataset.csv
│   └── feature_engineered_healthcare_dataset.csv
│
├── Images/
│   ├── age_disribution.png
│   ├── billing_by_admission_type.png
│   ├── admissions_by_month.png
│   └── ... other EDA visualizations
│
├── src/
│   ├── Data_overview.py
│   ├── Data_cleaning.py
│   ├── Univariate_analysis.py
│   ├── bivariate_analysis.py
│   ├── feature_engineering.py
│   ├── business_analysis.py
│   └── utils.py
│
├── Documentation/
│   ├── Initial_Observations.md
│   └── Data_Cleaning_Report.md
│
├── LICENSE
└── README.md
```

## ▶️ How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/Yogesh0806/Healthcare-Analytics-End-to-End.git
cd Healthcare-Analytics-End-to-End
```

### 2. Install dependencies

```bash
pip install pandas numpy matplotlib seaborn
```

### 3. Execute the Python scripts

Run the scripts from the project root in the following order:

```bash
python src/Data_overview.py
python src/Data_cleaning.py
python src/Univariate_analysis.py
python src/bivariate_analysis.py
python src/feature_engineering.py
python src/business_analysis.py
```

The analysis scripts generate visualizations in `Images/` and processed datasets in `Dataset/`.

## 🚧 Project Status & Next Steps

| Project Phase | Status |
|---|---|
| Dataset profiling | Completed |
| Data cleaning and preprocessing | Completed |
| Univariate analysis | Completed |
| Bivariate analysis | Completed |
| Feature engineering | Completed |
| Business analysis | Completed |
| Python analytics workflow | Completed |
| Power BI dashboard | Planned |

**Next phase:** Build an interactive Power BI dashboard using the feature-engineered dataset, with KPIs and filters for patient demographics, admissions, medical conditions, billing, and length of stay.


## 👨‍💻 Author

**Yogesh Yadav**

Data Analytics | Python | SQL | Power BI

- [GitHub](https://github.com/Yogesh0806)
- [LinkedIn](https://www.linkedin.com/in/yogesh-yadav-b0b457330/)

---

If you find this project useful, feel free to explore the analysis scripts and visualizations.
