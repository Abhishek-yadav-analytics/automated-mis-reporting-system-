-- Automated MIS Reporting System | PostgreSQL table definition
CREATE TABLE IF NOT EXISTS daily_department_performance (
 report_date DATE NOT NULL,
 department VARCHAR(60) NOT NULL,
 tasks_target INTEGER NOT NULL CHECK(tasks_target >= 0),
 tasks_completed INTEGER NOT NULL CHECK(tasks_completed >= 0),
 pending_tasks INTEGER NOT NULL CHECK(pending_tasks >= 0),
 sla_target_pct NUMERIC(6,4) NOT NULL,
 sla_achieved_pct NUMERIC(6,4) NOT NULL,
 errors_reported INTEGER NOT NULL CHECK(errors_reported >= 0),
 PRIMARY KEY (report_date, department)
);
