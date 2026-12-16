# Customer Churn & Retention Analysis

Which telecom customers leave, and whom should the company try to keep first?

## Table of contents
- [Business problem](#business-problem)
- [Objectives](#objectives)
- [Dataset](#dataset)
- [Tools](#tools)
- [Project files](#project-files)
- [Process](#process)
- [Results](#results)
- [Recommendations](#recommendations)
- [How to run](#how-to-run)
- [Limitations](#limitations)

## Business problem
A telecom company is losing customers. To act, it needs to know which groups leave most often and where to focus its retention effort.

## Objectives
- Measure the overall churn rate.
- Compare churn by contract, payment method, internet service and tenure.
- Identify a high-risk customer group.
- Suggest actions the company can test.

## Dataset
[IBM sample data](https://github.com/IBM/telco-customer-churn-on-icp4d) about a fictional telecom company: 7,043 customers and 21 columns.

| Column | Meaning |
|---|---|
| `customerID` | Unique customer ID |
| `tenure` | Months as a customer |
| `Contract` | Month-to-month, one year or two year |
| `PaymentMethod` | How the customer pays |
| `InternetService` | DSL, fiber optic or none |
| `MonthlyCharges`, `TotalCharges` | Billing amounts |
| `Churn` | Whether the customer left (Yes/No) |

## Tools
SQL, Python (Pandas, Matplotlib), Excel

## Project files
| File | What it contains |
|---|---|
| `Telco-Customer-Churn.csv` | Raw data |
| `churn_queries.sql` | Five analysis queries |
| `churn_analysis.py` | Cleaning, churn rates and charts |
| `churn_report.xlsx` | Summary sheet with COUNTIFS formulas, plus the data |
| `churn_by_*.png` | Charts created by the Python script |

## Process
1. **Cleaning:** `TotalCharges` is blank for customers who have just joined. The Python script converts the column to numbers and sets blanks to 0.
2. **SQL analysis:** `GROUP BY` and `CASE` are used to calculate churn by contract, payment method and tenure group, and to measure the high-risk group.
3. **Python charts:** churn rate is plotted by contract, payment method and internet service.
4. **Excel report:** `COUNTIFS` formulas count customers and churned customers for each group.

## Results
**Overall churn: 26.54%** (1,869 of 7,043 customers).

### Contract
![Churn by contract](churn_by_Contract.png)

| Contract | Customers | Churn rate |
|---|---|---|
| Month-to-month | 3,875 | 42.71% |
| One year | 1,473 | 11.27% |
| Two year | 1,695 | 2.83% |

### Payment method
![Churn by payment method](churn_by_PaymentMethod.png)

| Payment method | Customers | Churn rate |
|---|---|---|
| Electronic check | 2,365 | 45.29% |
| Mailed check | 1,612 | 19.11% |
| Bank transfer (automatic) | 1,544 | 16.71% |
| Credit card (automatic) | 1,522 | 15.24% |

### Internet service
![Churn by internet service](churn_by_InternetService.png)

| Internet service | Churn rate |
|---|---|
| Fiber optic | 41.89% |
| DSL | 18.96% |
| None | 7.40% |

### Tenure
| Months | Customers | Churn rate |
|---|---|---|
| 0-12 | 2,186 | 47.44% |
| 13-24 | 1,024 | 28.71% |
| 25-48 | 1,594 | 20.39% |
| 49-72 | 2,239 | 9.51% |

### High-risk group
Month-to-month, fiber optic customers in their first year:
- 916 customers
- 70.20% churn
- 273 still active

## Recommendations
These are ideas to test, not proven fixes.

1. Contact the 273 active high-risk customers first.
2. Trial an offer for moving from month-to-month to a one-year contract.
3. Give new customers extra support during their first year.
4. Encourage automatic payment and measure whether churn changes.

## How to run
**Python**
```bash
pip install pandas matplotlib
python churn_analysis.py
```
Keep the CSV file in the same folder as the script.

**SQL**

Import `Telco-Customer-Churn.csv` into MySQL as a table named `telco`, then run `churn_queries.sql`.

## Limitations
- This is sample data about a fictional company.
- It is a single snapshot without dates, so 26.54% is not a monthly or yearly rate.
- The patterns show association, not cause.
- The high-risk group was chosen after exploring the data and has not been tested on new data.

## Author
**Nirpalsinh Solanki**
[GitHub profile](https://github.com/nirpalsolanki3473-arch)
