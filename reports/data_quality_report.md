# Data Quality Assessment Report
## Amazon India – Revenue Leakage & Order Cancellation Intelligence

### 1. Report Overview

This report documents the data quality assessment and cleaning process performed on the Amazon India Sales Report dataset.

The objective was to evaluate the dataset's structure, identify missing and inconsistent values, check duplicate records, validate important fields, and prepare a reliable dataset for business analysis and dashboard development.

### 2. Dataset Information

| Attribute | Details |
|---|---|
| Dataset Name | Amazon Sale Report |
| Source | Kaggle |
| Dataset Link | https://www.kaggle.com/datasets/thedevastator/unlock-profits-with-e-commerce-sales-data |
| Original Records | 128,975 |
| Original Columns | 24 |
| Final Cleaned Columns | 22 |
| Final Records | 128,975 |
| Reporting Period | March–June 2022 |

**Note:** The dataset is sourced from Kaggle and is not independently verified as an official Amazon internal dataset.

### 3. Initial Data Quality Assessment

The original dataset was examined for:

- Missing values
- Duplicate records
- Incorrect data types
- Inconsistent column names
- Invalid date values
- Unusual quantity and amount values
- Inconsistent geographical information

Initial dataset dimensions were **128,975 rows and 24 columns**.

### 4. Missing Value Analysis

The following missing values were identified in the original dataset:

| Column | Missing Records | Missing Percentage |
|---|---:|---:|
| fulfilled_by | 89,698 | 69.55% |
| promotion_ids | 49,153 | 38.11% |
| unnamed:_22 | 49,050 | 38.03% |
| currency | 7,795 | 6.04% |
| amount | 7,795 | 6.04% |
| courier_status | 6,872 | 5.33% |
| ship_city | 33 | 0.03% |
| ship_state | 33 | 0.03% |
| ship_postal_code | 33 | 0.03% |
| ship_country | 33 | 0.03% |

**Treatment of Missing Values:**

- Missing values in `fulfilled_by` and `promotion_ids` were retained because they may represent unavailable or non-applicable information.
- Missing `amount` values were not replaced with zero because an unknown amount must not be interpreted as a genuine zero-value transaction.
- Missing geographical values were retained and represented as `Unknown` in the dashboard's state filter where appropriate.
- Missing courier information was retained rather than artificially populated.
- The `unnamed:_22` column was removed after inspection because it contained only `False` and missing values and did not provide useful analytical information.

### 5. Duplicate Record Assessment

The original dataset contained:

- Total records: 128,975
- Exact duplicate rows: 0
- Unique Order IDs: 120,378
- Repeated Order IDs: 8,597

Repeated Order IDs were not removed because a single order can contain multiple product or item records.

No exact duplicate rows were found.

### 6. Data Type and Format Corrections

The following cleaning operations were performed:

- Column names were converted into lowercase snake_case format.
- Leading and trailing whitespace was removed from text columns.
- The `date` column was converted into a proper datetime format.
- The `qty` column was maintained as an integer.
- The `amount` column was converted into a numeric format.
- The `b2b` column was maintained as a Boolean field.
- The original `index` column was removed because it represented a sequential row index rather than a meaningful business attribute.

Date validation identified **zero invalid dates** after conversion using the original date format.

### 7. Quantity and Amount Validation

The following unusual but valid observations were identified:

| Quality Check | Result |
|---|---:|
| Zero Quantity Records | 12,807 |
| Zero Amount Records | 2,343 |
| Negative Amount Records | 0 |
| Missing Amount Records | 7,795 |

Zero-quantity records were retained because they were present in the source data and were not automatically treated as errors.

Zero-amount records were also retained because they may represent specific order or fulfilment situations.

### 8. Cancelled Order Amount Investigation

The dataset contained 18,332 cancelled records.

Among these:

- Cancelled records with available Amount: 10,766
- Cancelled records with missing Amount: 7,566
- Percentage of cancelled records with missing Amount: 41.27%
- Observed cancelled order value: ₹6,919,284.30

Missing cancelled amounts were not interpreted as actual zero-value cancellations.

The observed cancelled order value represents only the sum of available Amount values for cancelled records. It does not represent confirmed refunds, actual revenue loss, or profit loss.

### 9. Geographical Data Standardization

Geographical fields were reviewed to improve consistency in regional analysis.

The following corrections were applied where the available location information supported the mapping:

- NEW DELHI → DELHI
- RAJSHTHAN / RAJSTHAN / RJ → RAJASTHAN
- ORISSA → ODISHA
- PONDICHERRY → PUDUCHERRY
- AR → ARUNACHAL PRADESH
- PB and verified Punjab-related location variants → PUNJAB
- NL → NAGALAND, after checking supporting city and postal-code information.

One ambiguous `APO` record was retained without assigning an unverified state.

The 33 records with missing geographical information were also retained.

### 10. Columns Removed

Two columns were removed during cleaning:

| Column | Reason |
|---|---|
| index | Sequential row index with no analytical value |
| unnamed:_22 | Uninformative column containing only False and missing values |

After removal, the dataset contained 22 columns.

### 11. Final Data Quality Validation

The final cleaned and feature-engineered dataset was saved successfully.

| Validation Metric | Final Result |
|---|---:|
| Total Records | 128,975 |
| Total Columns | 31 |
| Unique Orders | 120,378 |
| Exact Duplicate Rows in Original Data | 0 |
| Invalid Dates | 0 |
| Negative Amount Records | 0 |

The final feature-engineered and standardized dataset was saved as:

`amazon_sales_features_standardized.csv`

### 12. Data Quality Decisions

The following decisions were made to preserve data integrity:

1. No records were deleted simply because they contained missing values.
2. Repeated Order IDs were retained because they can represent multiple product records within an order.
3. Missing Amount values were not automatically replaced with zero.
4. Zero-quantity and zero-amount records were retained for analysis.
5. Ambiguous geographical information was not forcefully mapped.
6. Original raw data was preserved separately from cleaned and processed data.

### 13. Limitations

The source dataset does not provide verified individual customer identifiers, actual refund payment amounts, or product cost information.

Therefore, the analysis focuses on order cancellation patterns, available order amounts, fulfilment performance, product categories, and geographical trends.

The project does not claim to calculate actual refunds, net profit, or confirmed financial losses.

### 14. Conclusion

The data quality assessment helped identify missing values, validate records, standardize data formats, and improve geographical consistency.

The final dataset preserves all 128,975 original records while removing two uninformative columns and adding analytical features.

The prepared dataset provides a structured foundation for business analysis, cancellation intelligence, and interactive Streamlit dashboard reporting.