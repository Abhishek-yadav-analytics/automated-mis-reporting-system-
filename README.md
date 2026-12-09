# Automated MIS Reporting System

## Project overview
A reproducible portfolio project demonstrating daily and monthly department performance reporting, KPI summaries, target-vs-achievement analysis, department comparisons and exception reporting.

**Dataset:** 450 synthetic department-day records across 5 departments, 1 January–31 March 2026. No real company or employee data is used.

## Business questions
- Are departments meeting daily and monthly work targets?
- Which departments have lower completion or SLA performance?
- How much work remains pending?
- Which dates and departments need attention?
- How can recurring reports be refreshed without rebuilding summaries manually?

## Tools
- **Excel:** KPI dashboard workbook, department/month summaries, exception sheet and charts
- **Power Query:** documented repeatable import, cleaning and refresh workflow
- **PostgreSQL:** table schema plus daily, weekly, monthly and exception reporting queries
- **Python:** deterministic synthetic data generation, data-quality validation and Excel workbook generation
- **Power BI:** DAX measures and report design guidance; a native PBIX still needs to be built and tested in Power BI Desktop

## Repository contents
- `python/generate_dataset.py` — generates the 450-row synthetic source CSV
- `python/validate_dataset.py` — checks row count, unique date/department pairs, missing values and numeric validity
- `python/build_workbook.py` — creates the formatted Excel MIS workbook with KPI dashboard, summaries, exception list and charts
- `sql/schema.sql` — PostgreSQL table definition
- `sql/mis_reporting_queries.sql` — seven reporting queries (run after importing the CSV)
- `powerbi/mis_reporting_measures.dax` — DAX measures
- `docs/POWER_QUERY_AND_REFRESH_GUIDE.md` — repeatable refresh instructions
- `docs/DATA_DICTIONARY_AND_RULES.md` — field definitions and exception logic
- `.github/workflows/mis-validation.yml` — automated generation, validation, Excel build, PostgreSQL import and SQL reporting

## Automated validation
The latest workflow run completed successfully:
[Open successful GitHub Actions run](https://github.com/Abhishek-yadav-analytics/automated-mis-reporting-system-/actions/runs/48271447297)

Verified results from the run:
- 450 records imported into PostgreSQL
- 5 departments
- 51,335 target tasks and 49,068 completed tasks
- Overall achievement: 95.58%
- Pending tasks: 3,851
- Average SLA achievement: 95.15%
- Python validation: 0 duplicate date/department pairs, 0 missing cells and 0 negative numeric values
- All seven SQL reporting queries executed successfully after the data import

### Download the generated Excel workbook and reports
Open the successful workflow run above. At the bottom of the run summary, open **Artifacts** and download **mis-validation-and-sql-reports**. The ZIP contains:
- `excel/Automated_MIS_Reporting_Workbook.xlsx`
- `data/daily_department_performance.csv`
- `reports/data_validation_output.txt`
- `reports/sql_query_output.txt`

The artifact is retained by GitHub for a limited period (currently until 9 March 2027).

## Run locally
1. Install Python, pandas and openpyxl.
2. Run `python python/generate_dataset.py`.
3. Run `python -m pip install pandas openpyxl`.
4. Run `python python/validate_dataset.py`.
5. Run `python python/build_workbook.py` to create the Excel workbook.
6. Create the PostgreSQL table with `psql -f sql/schema.sql`.
7. Import the CSV using psql: `\\copy daily_department_performance FROM 'data/daily_department_performance.csv' WITH (FORMAT csv, HEADER true)`.
8. Run `psql -f sql/mis_reporting_queries.sql`.

## KPI definitions
- Achievement % = total completed tasks / total target tasks
- Average SLA % = average of daily SLA achievement percentages
- Exception = achievement below 90%, SLA below the 95% target, or 5+ reported errors

## Important limitations
All records are synthetic. Department task volumes are not directly comparable productivity measures without task-complexity context. The exception flag identifies records for review; it does not explain the cause of underperformance. DAX measures and Power Query steps are prepared, but do not describe a native Power BI `.pbix` report as completed until it has been built and tested in Power BI Desktop.
