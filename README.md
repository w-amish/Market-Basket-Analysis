# Market Basket Analysis

## Project Details
- Developed by: Amish Waqar
- Institution: ABES Engineering College
- Branch: B.Tech Computer Science and Engineering
- Program: HCLTech Career Shaper
- Domain: Retail and E-commerce

## Problem Statement

Retail businesses need to understand customer purchasing behaviour to improve product placement, promotional strategies and cross-selling opportunities. This project identifies products that are frequently purchased together using Market Basket Analysis.

## Objectives

- Clean and preprocess grocery transaction data using Python.
- Identify frequently purchased product pairs.
- Calculate Support, Confidence and Lift.
- Perform SQL self-joins using Oracle SQL.
- Verify Python results against SQL results.
- Develop an interactive Power BI dashboard.

## Technologies Used

- Python
- Pandas
- Oracle SQL
- Microsoft Power BI
- Visual Studio Code
- Git and GitHub

## Dataset

The project uses a synthetic grocery transaction dataset designed to simulate retail purchasing patterns.

- Raw records: 4,305
- Cleaned records: 4,270
- Total transactions: 1,000
- Unique products: 16
- Unique product pairs: 110

The dataset contains missing values, duplicate records, rare products and single-item baskets for testing data-cleaning procedures.

## KPI Definitions

**Support:** Number of transactions containing both products divided by the total number of transactions.

**Confidence:** Number of transactions containing both products divided by the number of transactions containing the antecedent product.

**Lift:** Confidence divided by the support of the consequent product. A lift greater than 1 indicates a positive association.

## Project Methodology

1. Import grocery transaction data.
2. Remove missing values and duplicate records.
3. Group products by transaction ID.
4. Generate unique product pairs.
5. Calculate association metrics.
6. Perform Oracle SQL self-joins.
7. Compare Python and SQL results.
8. Visualize results using Power BI.

## Project Results

- Total transactions: 1,000
- Unique products: 16
- Unique product pairs: 110
- Average pair lift: approximately 1.15
- SQL and Python mismatched pairs: 0
- Most frequently purchased pair: Bread and Milk
- Bread and Milk pair count: 408
- Single-item baskets: 97
- Remaining duplicate records: 0

## Power BI Dashboard

The dashboard includes:

- Total Transactions KPI
- Total Products KPI
- Total Product Pairs KPI
- Average Lift KPI
- Top 10 Frequently Purchased Product Pairs
- Product Association Matrix
- Association Rules Table
- Interactive Product Slicer

## Project Structure

- data/ — Raw dataset, cleaned dataset and analysis results
- python/ — Python analysis and SQL generation scripts
- sql/ — Oracle SQL script
- dashboard/ — Power BI dashboard
- reports/ — ER diagram, data-quality report and insights summary

## Execution Instructions

Install the required Python libraries:

`python -m pip install -r requirements.txt`

Run the Python analysis:

`python python/analysis.py`

Generate the Oracle SQL script:

`python python/generate_sql.py`

Execute market_basket.sql using Oracle FreeSQL in a fresh schema.

Open Market_Basket.pbix using Power BI Desktop.

## Limitations

The dataset is synthetic and does not represent actual supermarket sales. The product slicer filters the first product in each stored pair. The findings demonstrate analytical techniques rather than verified real-world consumer behaviour.

## Conclusion

This project demonstrates the integration of Python, Oracle SQL and Power BI to analyse retail purchasing patterns. The agreement between Python and SQL pair counts validates the consistency of the implemented analysis.