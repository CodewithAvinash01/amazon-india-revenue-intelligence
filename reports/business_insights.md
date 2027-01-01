# Amazon India – Revenue Leakage & Order Cancellation Intelligence

## 1. Project Overview

This project analyzes Amazon India e-commerce sales data using Python and Pandas to identify order cancellation patterns, observed cancelled order value, category performance, regional trends, and fulfilment-related differences.

The objective is to transform raw transactional data into meaningful business insights that can support better operational monitoring and decision-making.

## 2. Business Problem

E-commerce businesses face operational challenges due to order cancellations, fulfilment differences, and regional variations in order activity.

This analysis focuses on answering the following questions:

- How frequently are orders cancelled?
- Which product categories have higher cancellation rates?
- Which states show comparatively higher cancellation rates?
- How does cancellation performance differ between Amazon and Merchant fulfilment?
- How does order activity change month by month?
- What operational improvements could be investigated?

## 3. Dataset Overview

- Dataset: Amazon Sale Report
- Source: Kaggle
- Original dataset rows: 128,975
- Original columns: 24
- Feature-engineered dataset columns: 31
- Analysis period: March–June 2022
- Tools: Python, Pandas, NumPy, Matplotlib, Seaborn, Plotly

Dataset source: https://www.kaggle.com/datasets/thedevastator/unlock-profits-with-e-commerce-sales-data

Note: This is a third-party Kaggle dataset and is not represented as an official Amazon-owned dataset.

## 4. Data Cleaning and Preparation

The following activities were performed:

- Standardized column names into lowercase snake_case.
- Removed unnecessary index and unnamed columns.
- Converted date values into datetime format.
- Removed unnecessary whitespace from text fields.
- Standardized state names and corrected verified spelling variations.
- Merged verified state abbreviations with their corresponding state names.
- Preserved missing Amount values instead of assuming they were zero.
- Retained zero-quantity and zero-amount records for investigation.
- Retained repeated Order IDs because an order may contain multiple product records.
- Checked exact duplicate records.
- Investigated missing geographical information.

Final standardized dataset: 128,975 rows and 31 columns.

## 5. Feature Engineering

The following features were created:

- year
- month_number
- month_name
- day_name
- day_of_week
- is_cancelled
- order_value_band
- quantity_type
- cancelled_order_value

These features support time-based analysis, cancellation monitoring, and order segmentation.

## 6. Key Performance Indicators

| KPI | Result |
|---|---:|
| Total unique orders | 120,378 |
| Cancelled unique orders | 17,185 |
| Order-level cancellation rate | 14.28% |
| Cancelled records with available Amount | 10,766 |
| Observed cancelled order value | ₹69,19,284.30 |

The observed cancelled order value represents the sum of available Amount values for cancelled records. It is not a confirmed refund amount, revenue loss, or profit loss.

## 7. Monthly Performance Insights

- April 2022 recorded the highest available order value in the dataset.
- May and June showed lower available order value compared with April.
- March contains only 171 records and represents a partial observation period.
- Monthly Amount totals include records across different order statuses and should not be interpreted as completed net sales.

## 8. Category-wise Insights

- Set was the largest category by available Amount.
- Kurta was the second-largest category by available Amount.
- Set recorded the highest category-level cancellation rate at 14.59%.
- Kurta followed closely at 14.55%.
- Dupatta had only three records, so its cancellation rate is not statistically meaningful for comparison.

## 9. State-wise Insights

- Himachal Pradesh recorded the highest cancellation rate among states with at least 100 records: 18.53%.
- Kerala followed with 17.84%.
- Maharashtra recorded the highest number of cancelled records: 2,966.
- Uttar Pradesh recorded 1,604 cancelled records and a cancellation rate of 15.08%.
- State comparisons use a minimum threshold of 100 records to reduce misleading conclusions from very small samples.

## 10. Fulfilment Performance

| Fulfilment | Record-level cancellation rate |
|---|---:|
| Amazon | 12.79% |
| Merchant | 17.47% |

Merchant fulfilment showed a higher record-level cancellation rate than Amazon fulfilment.

The difference is an observation, not proof that fulfilment type causes cancellations. Further investigation into logistics, seller operations, and order characteristics would be required.

## 11. Business Recommendations

1. Investigate cancellation patterns in the Set and Kurta categories.
2. Review fulfilment processes for Merchant-fulfilled orders.
3. Monitor states with comparatively high cancellation rates.
4. Investigate the reasons behind cancellations before implementing operational changes.
5. Monitor monthly trends using consistent full-month comparisons.
6. Improve the completeness and accuracy of geographical and order-value information.
7. Track cancelled orders separately from completed orders in business reporting.

## 12. Data Limitations

- The dataset does not provide confirmed actual refund amounts.
- Product cost information is unavailable, so actual profit loss cannot be calculated.
- Individual customer identifiers are unavailable for customer-level analysis.
- Some cancelled records have missing Amount values.
- Some geographical records are incomplete or ambiguous.
- The dataset covers March–June 2022 and should not be treated as current marketplace performance.

## 13. Conclusion

The analysis identified meaningful differences in cancellation patterns across product categories, geographical regions, and fulfilment methods.

The overall order-level cancellation rate was 14.28%. Merchant fulfilment showed a higher record-level cancellation rate than Amazon fulfilment, while Set and Kurta were the leading categories by cancellation rate.

These findings provide a foundation for further operational investigation and the development of an interactive business intelligence dashboard.