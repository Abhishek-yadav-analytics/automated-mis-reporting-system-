# Automated MIS Reporting System

## Project overview
A portfolio project demonstrating a repeatable MIS reporting workflow for daily and monthly department performance. It converts operational data into KPI summaries, target-vs-achievement reporting, department comparisons and exception reports.

**Dataset:** synthetic practice data; not actual company or employee records.  
**Period:** 1 January–31 March 2026  
**Coverage:** 450 department-day records across 5 departments.

## Business questions
- Are departments meeting daily and monthly work targets?
- Which departments have lower completion or SLA performance?
- How much work remains pending?
- Which dates and departments need attention?
- How can a recurring report be refreshed without rebuilding summaries manually?

## Tools
- Microsoft Excel: KPI workbook, summaries and charts
- Power Query: documented repeatable import, cleaning and refresh workflow
- PostgreSQL: daily, weekly, monthly and exception queries
- Power BI: DAX measures and report build guide (native PBIX is a separate completion step)

## Project files
- `data/daily_department_performance.csv` — source dataset
- `excel/Automated_MIS_Reporting_Workbook.xlsx` — workbook with dashboard, source data, department/monthly summaries and exception list
- `sql/mis_reporting_queries.sql` — PostgreSQL reporting queries
- `powerbi/mis_reporting_measures.dax` — DAX measures
- `docs/POWER_QUERY_AND_REFRESH_GUIDE.md` — repeatable refresh instructions
- `docs/DATA_DICTIONARY_AND_RULES.md` — field definitions and exception logic
- `python/validate_dataset.py` — reproducible data-quality checks

## KPI definitions
- Achievement % = total completed tasks / total target tasks
- Average SLA % = average daily SLA achievement
- Exception = achievement below 90%, SLA below the 95% target, or 5+ reported errors

## Important limitation
The data is synthetic and designed for learning. The Excel workbook and SQL scripts are provided; Power Query steps are documented and DAX measures are prepared. Do not describe a native Power BI `.pbix` file as completed until one is built and tested in Power BI Desktop.
