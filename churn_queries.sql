-- MySQL: import Telco-Customer-Churn.csv as a table named telco
-- (MySQL Workbench: right-click your schema > Table Data Import Wizard)

-- first check: how many customers left?
SELECT COUNT(*) AS customers,
       SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END) AS churned,
       ROUND(100.0*AVG(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END),2) AS churn_pct
FROM telco;

-- does contract type matter?
SELECT Contract, COUNT(*) AS customers,
       ROUND(100.0*AVG(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END),2) AS churn_pct
FROM telco GROUP BY Contract ORDER BY churn_pct DESC;

-- payment method
SELECT PaymentMethod, COUNT(*) AS customers,
       ROUND(100.0*AVG(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END),2) AS churn_pct
FROM telco GROUP BY PaymentMethod ORDER BY churn_pct DESC;

-- new vs old customers
SELECT CASE WHEN tenure<=12 THEN '0-12' WHEN tenure<=24 THEN '13-24'
            WHEN tenure<=48 THEN '25-48' ELSE '49-72' END AS tenure_months,
       COUNT(*) AS customers,
       ROUND(100.0*AVG(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END),2) AS churn_pct
FROM telco GROUP BY 1 ORDER BY MIN(tenure);

-- the group I am most worried about: monthly + fiber + first year
SELECT COUNT(*) AS customers,
       SUM(CASE WHEN Churn='No' THEN 1 ELSE 0 END) AS still_active,
       ROUND(100.0*AVG(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END),2) AS churn_pct
FROM telco
WHERE Contract='Month-to-month' AND InternetService='Fiber optic' AND tenure<=12;
