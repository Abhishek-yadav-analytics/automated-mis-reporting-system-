-- Automated MIS Reporting System | PostgreSQL
CREATE TABLE IF NOT EXISTS daily_department_performance (
 report_date DATE NOT NULL, department VARCHAR(60) NOT NULL,
 tasks_target INTEGER NOT NULL CHECK(tasks_target>=0),
 tasks_completed INTEGER NOT NULL CHECK(tasks_completed>=0),
 pending_tasks INTEGER NOT NULL CHECK(pending_tasks>=0),
 sla_target_pct NUMERIC(6,4) NOT NULL, sla_achieved_pct NUMERIC(6,4) NOT NULL,
 errors_reported INTEGER NOT NULL CHECK(errors_reported>=0),
 PRIMARY KEY(report_date,department)
);
-- Import with psql: \copy daily_department_performance FROM 'data/daily_department_performance.csv' WITH(FORMAT csv,HEADER true);
-- Overall KPI scorecard
SELECT COUNT(*) reporting_records, COUNT(DISTINCT department) departments,
 SUM(tasks_target) total_tasks_target, SUM(tasks_completed) total_tasks_completed,
 ROUND(100.0*SUM(tasks_completed)/NULLIF(SUM(tasks_target),0),2) achievement_pct,
 SUM(pending_tasks) pending_tasks, ROUND(AVG(sla_achieved_pct)*100,2) avg_sla_pct,
 SUM(errors_reported) total_errors FROM daily_department_performance;
-- Daily scorecard
SELECT report_date,department,tasks_target,tasks_completed,
 ROUND(100.0*tasks_completed/NULLIF(tasks_target,0),2) achievement_pct,
 pending_tasks,ROUND(sla_achieved_pct*100,2) sla_pct,errors_reported
FROM daily_department_performance ORDER BY report_date DESC,department;
-- Monthly target vs achievement
SELECT DATE_TRUNC('month',report_date)::date report_month,SUM(tasks_target) target,
 SUM(tasks_completed) completed,
 ROUND(100.0*SUM(tasks_completed)/NULLIF(SUM(tasks_target),0),2) achievement_pct,
 SUM(pending_tasks) pending FROM daily_department_performance GROUP BY 1 ORDER BY 1;
-- Department performance
SELECT department,SUM(tasks_target) target,SUM(tasks_completed) completed,
 ROUND(100.0*SUM(tasks_completed)/NULLIF(SUM(tasks_target),0),2) achievement_pct,
 ROUND(AVG(sla_achieved_pct)*100,2) avg_sla_pct,SUM(errors_reported) errors
FROM daily_department_performance GROUP BY department ORDER BY achievement_pct DESC;
-- Exceptions
SELECT report_date,department,tasks_target,tasks_completed,pending_tasks,
 ROUND(100.0*tasks_completed/NULLIF(tasks_target,0),2) achievement_pct,
 ROUND(sla_achieved_pct*100,2) sla_pct,errors_reported
FROM daily_department_performance
WHERE tasks_completed<tasks_target*0.90 OR sla_achieved_pct<sla_target_pct OR errors_reported>=5
ORDER BY report_date DESC,department;
-- Weekly summary
SELECT DATE_TRUNC('week',report_date)::date week_start,department,SUM(tasks_target) target,
 SUM(tasks_completed) completed,ROUND(100.0*SUM(tasks_completed)/NULLIF(SUM(tasks_target),0),2) achievement_pct,
 SUM(pending_tasks) pending FROM daily_department_performance GROUP BY 1,2 ORDER BY 1,2;
-- Exception count by department
SELECT department,COUNT(*) FILTER(WHERE tasks_completed<tasks_target*0.90 OR sla_achieved_pct<sla_target_pct OR errors_reported>=5) exception_days
FROM daily_department_performance GROUP BY department ORDER BY exception_days DESC;
