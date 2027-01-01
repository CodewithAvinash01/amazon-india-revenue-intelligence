# Amazon India – Revenue Leakage & Order Cancellation Intelligence

### An End-to-End Python Data Analytics Project

An end-to-end data analytics project focused on analyzing e-commerce order cancellation patterns, investigating data quality issues, identifying business trends, and presenting actionable insights through an interactive Streamlit dashboard.

---

## Project Overview

E-commerce businesses process thousands of orders, but not every order reaches successful completion. Order cancellations can create operational challenges and affect business performance.

This project analyzes an Amazon India Sales Report dataset containing **128,975 records** to understand order cancellation patterns across different months, product categories, geographical regions, and fulfilment methods.

Using Python, Pandas, NumPy, Streamlit, and Plotly, I transformed raw order data into an analytical dataset and developed an interactive dashboard for business exploration.

## Business Objectives

The project aims to answer the following business questions:

- What is the overall order cancellation rate?
- How do order and cancellation patterns change over time?
- Which product categories have higher cancellation rates?
- Which geographical regions show comparatively higher cancellation rates?
- How do Amazon-fulfilled and merchant-fulfilled orders compare?
- What is the observed cancelled order value based on available Amount records?
- What operational improvements could be investigated using these findings?

## Dataset Information

| Attribute | Details |
|---|---|
| Dataset | Amazon Sale Report |
| Source | Kaggle |
| Original Records | 128,975 |
| Original Columns | 24 |
| Cleaned Columns | 22 |
| Final Feature Dataset Columns | 31 |
| Unique Order IDs | 120,378 |
| Reporting Period | March–June 2022 |

**Dataset Source:** [Amazon Sale Report – Kaggle](https://www.kaggle.com/datasets/thedevastator/unlock-profits-with-e-commerce-sales-data)

Note: This is a Kaggle-hosted dataset and is not independently verified as an official internal Amazon dataset.

## Technology Stack

| Technology | Usage |
|---|---|
| Python | Main programming language |
| Pandas | Data manipulation and cleaning |
| NumPy | Numerical operations and feature engineering |
| Jupyter Notebook | Exploratory analysis and documentation |
| VS Code | Project development |
| Streamlit | Interactive dashboard |
| Plotly | Interactive data visualizations |

## Project Workflow

The project follows an end-to-end data analytics workflow:

1. **Data Collection:** Obtained the e-commerce sales dataset from Kaggle.
2. **Data Profiling:** Examined dataset structure, data types, missing values, duplicates, and unusual records.
3. **Data Cleaning:** Standardized column names, corrected data types, investigated missing values, and standardized geographical information.
4. **Feature Engineering:** Created additional variables for cancellation analysis, date-based analysis, quantity classification, and order value segmentation.
5. **Exploratory Data Analysis:** Investigated trends across months, product categories, states, and fulfilment methods.
6. **KPI Development:** Calculated unique orders, order-level cancellation rate, cancelled records, and observed cancelled order value.
7. **Dashboard Development:** Built an interactive dashboard using Streamlit and Plotly.
8. **Business Recommendations:** Identified patterns that may help guide further operational investigation.

## Data Cleaning and Preparation

The original dataset contained 128,975 records and 24 columns.

Major cleaning activities included:

- Standardizing column names into lowercase snake_case format.
- Removing two uninformative columns: `index` and `unnamed:_22`.
- Converting the date column into a proper datetime format.
- Standardizing text values by removing unnecessary whitespace.
- Investigating missing values across important columns.
- Checking exact duplicate records and repeated Order IDs separately.
- Validating quantity and amount fields.
- Standardizing verified state name variations.
- Preserving missing and unusual values when automatic replacement could distort the analysis.

### Data Quality Findings

| Data Quality Check | Result |
|---|---:|
| Original Records | 128,975 |
| Exact Duplicate Rows | 0 |
| Unique Order IDs | 120,378 |
| Repeated Order IDs | 8,597 |
| Missing Amount Records | 7,795 |
| Zero Quantity Records | 12,807 |
| Zero Amount Records | 2,343 |
| Negative Amount Records | 0 |
| Invalid Dates | 0 |

Repeated Order IDs were retained because a single order may contain multiple product records.

Missing Amount values were not automatically replaced with zero because an unavailable amount is not equivalent to a genuine zero-value transaction.

For more details, see [`reports/data_quality_report.md`](reports/data_quality_report.md).

## Feature Engineering

Nine additional analytical features were created:

| Feature | Purpose |
|---|---|
| year | Extracts the year from the order date |
| month_number | Identifies the numeric month |
| month_name | Provides month names for reporting |
| day_name | Identifies the day of the week |
| day_of_week | Numeric weekday representation |
| is_cancelled | Identifies cancelled records |
| order_value_band | Groups available amounts into value ranges |
| quantity_type | Classifies zero, single, and multiple quantities |
| cancelled_order_value | Captures available Amount values for cancelled records |

These features support time-based, cancellation, category, and order-value analysis.

## Key Performance Indicators

The project calculates the following primary KPIs:

| KPI | Result |
|---|---:|
| Total Unique Orders | 120,378 |
| Cancelled Unique Orders | 17,185 |
| Order Cancellation Rate | 14.28% |
| Cancelled Records | 18,332 |
| Cancelled Records with Available Amount | 10,766 |
| Observed Cancelled Order Value | ₹6,919,284.30 |

**Order Cancellation Rate Formula:**

`(Cancelled Unique Orders / Total Unique Orders) × 100`

`(17,185 / 120,378) × 100 ≈ 14.28%`

## Key Business Insights

### 1. Monthly Performance

- April 2022 recorded the highest available Amount total among the reported months.
- May and June showed lower available Amount totals compared with April.
- March contained only 171 records and was treated as a partial month.

### 2. Product Category Analysis

- Set and Kurta were the largest categories by available Amount.
- Set recorded a 14.59% record-level cancellation rate.
- Kurta recorded a 14.55% record-level cancellation rate.

### 3. Regional Analysis

- Himachal Pradesh had the highest record-level cancellation rate among states with at least 100 records: 18.53%.
- Maharashtra recorded the highest cancelled record count: 2,966.
- Uttar Pradesh recorded 1,604 cancelled records with a 15.08% record-level cancellation rate.

### 4. Fulfilment Analysis

| Fulfilment | Records | Cancelled Records | Cancellation Rate |
|---|---:|---:|---:|
| Amazon | 89,698 | 11,471 | 12.79% |
| Merchant | 39,277 | 6,861 | 17.47% |

Merchant-fulfilled records showed a higher cancellation rate than Amazon-fulfilled records.

This is an observed association and does not establish that fulfilment method caused the cancellations.

For additional findings and recommendations, see [`reports/business_insights.md`](reports/business_insights.md).

## Interactive Dashboard

The Streamlit dashboard provides an interactive view of the project's key business metrics.

### Dashboard Features

- Executive Overview
- Monthly Performance Analysis
- Category Intelligence
- Regional Intelligence
- Fulfilment Analysis
- Interactive Date, State, Category, and Fulfilment filters
- Detailed category-level analysis

### Dashboard Screenshots

Dashboard screenshots will be added here after final capture.

Suggested image files:


## 📊 Dashboard Preview

### 1. Executive Overview
![Executive Overview](images/executive_overview.png)

### 2. Monthly Performance
![Monthly Performance](images/monthly_performance.png)

### 3. Category Intelligence
![Category Intelligence](images/category_intelligence.png)

### 4. Regional Intelligence
![Regional Intelligence](images/regional_intelligence.png)

### 5. Fulfilment Analysis
![Fulfilment Analysis](images/fulfilment_analysis.png)

### 6. Business Insights
![Business Insights](images/business_insights.png)

### 7. Detailed Category Analysis
![Detailed Category Analysis](images/detailed_category_analysis.png)


## How to Run the Project

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Amazon-India-Revenue-Intelligence
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Environment

**Windows Command Prompt:**

```bash
.venv\Scripts\activate
```

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Add the Dataset

Download the dataset from Kaggle and place the original CSV file in:

```text
data/raw/Amazon Sale Report.csv
```

The processed dataset files should be generated using the project notebooks, following the documented workflow.

### 6. Run the Dashboard

```bash
streamlit run dashboard/app.py
```

The dashboard will open in your browser.

## Project Structure

```text
Amazon-India-Revenue-Intelligence/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_data_profiling.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_feature_engineering.ipynb
│   └── 04_business_analysis.ipynb
│
├── dashboard/
│   └── app.py
│
├── reports/
│   ├── business_insights.md
│   └── data_quality_report.md
│
├── images/
│
├── README.md
├── requirements.txt
└── .gitignore
```

## Business Recommendations

Based on the observed patterns:

1. Investigate the comparatively higher cancellation rate in merchant-fulfilled records.
2. Review cancellation trends in high-volume categories such as Set and Kurta.
3. Investigate regional cancellation patterns while considering record volumes.
4. Monitor monthly order and cancellation trends.
5. Improve data completeness for Amount, courier status, and geographical information.
6. Track actual refunds separately in future datasets.

These recommendations identify areas for further investigation rather than proving the causes of cancellations.

## Limitations

The source dataset does not provide verified individual customer identifiers, actual refund payment amounts, or product cost information.

Therefore:

- The project does not calculate actual customer-level behaviour.
- Observed cancelled order value is not equivalent to confirmed refunds.
- The project does not calculate actual profit loss or net profit.
- Monthly available Amount totals should not automatically be interpreted as net sales.

## Conclusion

This project demonstrates an end-to-end Python data analytics workflow, from raw data profiling and cleaning to feature engineering, business analysis, KPI development, and interactive dashboard creation.

It highlights how structured data analysis can help identify operational patterns and support data-driven business investigations.

---

**Project Category:** Data Analytics / Business Intelligence

**Primary Skills:** Python, Pandas, NumPy, Data Cleaning, Exploratory Data Analysis, Feature Engineering, Streamlit, Plotly

**Dataset:** Kaggle – Amazon Sale Report