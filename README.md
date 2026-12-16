# Customer Churn & Retention Analysis

**Which telecom customers leave, and whom should the company try to keep first?**

## Table of Contents
- [Business Problem](#business-problem)
- [Objectives](#objectives)
- [Dataset](#dataset)
- [Tools](#tools)
- [Project Files](#project-files)
- [Process](#process)
- [Power BI Dashboard](#power-bi-dashboard)
- [Results](#results)
- [Recommendations](#recommendations)
- [How to Run](#how-to-run)
- [Limitations](#limitations)

## Business Problem

A telecom company is losing customers. To act, it needs to know which groups leave most often and where to focus its retention efforts.

## Objectives

- Measure the overall churn rate.
- Compare churn by contract, payment method, internet service, and tenure.
- Identify a high-risk customer group.
- Build an interactive Power BI dashboard to communicate key findings.
- Suggest actions the company can test to improve customer retention.

## Dataset

[IBM Telco Customer Churn Sample Dataset](https://github.com/IBM/telco-customer-churn-on-icp4d) about a fictional telecom company, containing 7,043 customers and 21 columns.

| Column | Meaning |
|---|---|
| `customerID` | Unique customer ID |
| `tenure` | Months as a customer |
| `Contract` | Month-to-month, one year, or two year |
| `PaymentMethod` | How the customer pays |
| `InternetService` | DSL, fiber optic, or none |
| `MonthlyCharges`, `TotalCharges` | Billing amounts |
| `Churn` | Whether the customer left (Yes/No) |

## Tools

- **SQL (MySQL):** Data analysis, grouping, filtering, and business queries.
- **Python:** Pandas for data cleaning and analysis; Matplotlib for visualizations.
- **Excel:** Data summaries and COUNTIFS formulas.
- **Power BI:** Interactive dashboard, KPI cards, and customer churn visualizations.

## Project Files

| File | What it contains |
|---|---|
| `Telco-Customer-Churn.csv` | Raw dataset |
| `churn_queries.sql` | SQL analysis queries |
| `churn_analysis.py` | Data cleaning, churn rates, and charts |
| `churn_report.xlsx` | Summary sheet with COUNTIFS formulas and data |
| `churn.pbix` | Power BI dashboard file |
| `churn_powerbi.png` | Power BI dashboard screenshot |
| `churn_by_*.png` | Charts created by the Python script |

## Process

1. **Data Cleaning:** Converted `TotalCharges` to numeric values and handled blank values for new customers by replacing them with 0.
2. **SQL Analysis:** Used `GROUP BY`, aggregate functions, and `CASE` statements to calculate churn by contract, payment method, and tenure group, and identify high-risk customers.
3. **Python Analysis:** Used Pandas to calculate churn rates and Matplotlib to create visualizations.
4. **Excel Reporting:** Used `COUNTIFS` formulas to summarize customers and churned customers across different groups.
5. **Power BI Dashboard:** Created an interactive dashboard to present key performance indicators and analyze churn patterns across customer segments.

## Power BI Dashboard

The Power BI dashboard provides a visual overview of customer churn and helps identify customer segments with higher churn rates.

![Customer Churn Power BI Dashboard](churn_powerbi.png)

**Dashboard highlights:**
- Overall customer churn rate.
- Total customers and churned customers.
- Churn analysis by contract type.
- Customer churn patterns across different categories.
- Visual insights to support retention decisions.

[View the Power BI Dashboard Screenshot](https://github.com/nirpalsolanki3473-arch/customer-and-churn/blob/main/churn_powerbi.png)

## Results

**Overall Churn Rate: 26.54%** (1,869 out of 7,043 customers).

### Contract Analysis

![Churn by Contract](churn_by_Contract.png)

| Contract | Customers | Churn Rate |
|---|---:|---:|
| Month-to-month | 3,875 | 42.71% |
| One year | 1,473 | 11.27% |
| Two year | 1,695 | 2.83% |

### Payment Method Analysis

![Churn by Payment Method](churn_by_PaymentMethod.png)

| Payment Method | Customers | Churn Rate |
|---|---:|---:|
| Electronic check | 2,365 | 45.29% |
| Mailed check | 1,612 | 19.11% |
| Bank transfer (automatic) | 1,544 | 16.71% |
| Credit card (automatic) | 1,522 | 15.24% |

### Internet Service Analysis

![Churn by Internet Service](churn_by_InternetService.png)

| Internet Service | Churn Rate |
|---|---:|
| Fiber optic | 41.89% |
| DSL | 18.96% |
| None | 7.40% |

### Tenure Analysis

| Months | Customers | Churn Rate |
|---|---:|---:|
| 0–12 | 2,186 | 47.44% |
| 13–24 | 1,024 | 28.71% |
| 25–48 | 1,594 | 20.39% |
| 49–72 | 2,239 | 9.51% |

### High-Risk Customer Group

Month-to-month customers using fiber optic internet who are in their first year:

- **916 customers**
- **70.20% churn rate**
- **273 customers still active**

## Recommendations

These are ideas to test, not proven fixes.

1. Contact the 273 active high-risk customers first.
2. Test an offer encouraging month-to-month customers to move to a one-year contract.
3. Provide additional support to new customers during their first year.
4. Encourage automatic payment methods and measure whether churn changes.

## How to Run

### Python

```bash
pip install pandas matplotlib
python churn_analysis.py
```

Keep the CSV file in the same folder as the Python script.

### SQL

Import `Telco-Customer-Churn.csv` into MySQL as a table named `telco`, then execute `churn_queries.sql`.

### Power BI

Open `churn.pbix` using Microsoft Power BI Desktop to explore the dashboard.

## Limitations

- This is sample data about a fictional company.
- It is a single snapshot without dates, so 26.54% is not a monthly or yearly churn rate.
- The patterns show association, not causation.
- The high-risk group was selected after exploring the data and has not been tested on new data.

## Author

**Nirpalsinh Solanki**

[GitHub Profile](https://github.com/nirpalsolanki3473-arch)
