# Automated MIS Reporting System

## Project overview
A portfolio project demonstrating a repeatable MIS reporting workflow for daily and monthly department performance: KPI summaries, target-vs-achievement reporting, department comparisons and exception reports.

**Dataset:** synthetic practice data only; not actual company or employee records.  
**Coverage:** 450 department-day records across 5 departments, 1 January–31 March 2026.

## Business questions
- Are departments meeting daily and monthly work targets?
- Which departments have lower completion or SLA performance?
- How much work remains pending?
- Which dates and departments need attention?
- How can recurring reports be refreshed without rebuilding summaries manually?

## Tools
- Excel: KPI workbook, summaries and charts
- Power Query: documented repeatable import, cleaning and refresh workflow
- PostgreSQL: daily, weekly, monthly and exception queries
- Power BI: DAX measures and report design guide (native PBIX remains a separate completion step)
- Python: synthetic data generation and data-quality validation

## Repository contents
- `python/generate_dataset.py` — creates the 450-row synthetic source CSV
- `python/validate_dataset.py` — checks row count, uniqueness, missing values and numeric validity
- `sql/mis_reporting_queries.sql` — PostgreSQL table definition and seven reporting queries
- `powerbi/mis_reporting_measures.dax` — DAX measures
- `docs/POWER_QUERY_AND_REFRESH_GUIDE.md` — repeatable refresh instructions
- `docs/DATA_DICTIONARY_AND_RULES.md` — field definitions and exception logic
- `reports/initial_findings.md` — initial findings from the original synthetic sample
- `.github/workflows/mis-validation.yml` — automated Python validation and PostgreSQL import/query checks

## Run locally
1. Install Python and pandas.
2. Run `python python/generate_dataset.py`.
3. Run `python -m pip install pandas`.
4. Run `python python/validate_dataset.py`.
5. Create the PostgreSQL table using `sql/mis_reporting_queries.sql`, then import `data/daily_department_performance.csv` with psql `\\copy`.

## KPI definitions
- Achievement % = total completed tasks / total target tasks
- Average SLA % = average daily SLA achievement
- Exception = achievement below 90%, SLA below the 95% target, or 5+ reported errors

## Important limitations
All records are synthetic. Department task volumes are not directly comparable productivity measures without task-complexity context. DAX measures and Power Query steps are prepared, but do not describe a native Power BI `.pbix` report as completed until it has been built and tested in Power BI Desktop. The Excel workbook is included in the downloadable starter package, not yet committed as a workbook file in this repository.
