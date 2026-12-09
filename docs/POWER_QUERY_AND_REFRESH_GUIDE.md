# Power Query and Reporting Refresh Guide

1. In Excel, select Data → Get Data → From Text/CSV and choose the source CSV.
2. Set report_date to Date, department to Text, task/error fields to Whole Number, and SLA fields to Decimal Number.
3. Check blank values and duplicate date-department pairs.
4. Add achievement_pct = tasks_completed / tasks_target.
5. Add exception_flag when achievement_pct < 0.90, sla_achieved_pct < sla_target_pct, or errors_reported >= 5.
6. Close & Load to a table named daily_department_performance.
7. Create department and month summaries using Group By.
8. Replace/append the source export and choose Data → Refresh All.

Power BI suggested visuals: KPI cards for targets, completed, achievement, pending, SLA and exceptions; department bar chart; daily line chart; monthly target-vs-completed columns; exception detail table; date and department slicers. DAX measures are in powerbi/mis_reporting_measures.dax. This guide does not claim a native PBIX is complete.
