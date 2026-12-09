# Data Dictionary and Business Rules

Each row represents one department's daily operational performance. All records are synthetic.

| Field | Definition |
|---|---|
| report_date | Reporting date |
| department | Department name |
| tasks_target | Expected work items |
| tasks_completed | Completed work items |
| pending_tasks | Pending or carried-over work |
| sla_target_pct | SLA target (95%) |
| sla_achieved_pct | Actual SLA attainment |
| errors_reported | Errors recorded |

Achievement = tasks_completed / tasks_target. Exception = achievement below 90%, SLA below target, or at least 5 errors. Monthly achievement is total completed divided by total target. Department task volumes are not directly comparable productivity measures without task-complexity context.
