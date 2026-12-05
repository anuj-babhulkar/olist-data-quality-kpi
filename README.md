# E-commerce Data Quality Audit & Automated KPI Reporting

> Work in progress

Auditing, cleaning and reconciling ~100K orders from the Olist Brazilian e-commerce dataset,
then building an automated weekly KPI report and a dashboard.

**Tools:** SQL (DuckDB) · Python (pandas) · Power BI · Git

## Business problem
A marketplace's weekly reports are only as good as the raw extracts behind them.
Goal: find and fix data issues, define KPIs once, and automate the weekly report.

## Project plan
1. **Data quality audit:** nulls, duplicates, orphan keys, invalid timestamps
2. **KPI layer:** KPIs defined once as SQL views
3. **Automation:** one-command weekly report with a data-quality gate
4. **Reconciliation:** order items vs payments, with root-cause analysis

## How to run
1. Download the dataset into `data/` (see [data/README.md](data/README.md))
2. `pip install -r requirements.txt`
3. `python scripts/setup_db.py`

## Background
This project rebuilds, on public data, the type of work I did as a Technical Business
Analyst Intern at Surefy.ai (Feb–May 2026), where company data is confidential.
