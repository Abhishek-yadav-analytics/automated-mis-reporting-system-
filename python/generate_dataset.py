from pathlib import Path
import random
import csv
from datetime import date, timedelta

random.seed(20260331)
departments = ["Sales", "Customer Support", "Operations", "Finance", "Marketing"]
base_targets = {"Sales":110,"Customer Support":140,"Operations":125,"Finance":95,"Marketing":100}
out = Path(__file__).resolve().parents[1] / "data" / "daily_department_performance.csv"
out.parent.mkdir(parents=True, exist_ok=True)
fields = ["report_date","department","tasks_target","tasks_completed","pending_tasks","sla_target_pct","sla_achieved_pct","errors_reported"]
with out.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    start = date(2026,1,1)
    for day in range(90):
        d = start + timedelta(days=day)
        for dept in departments:
            target = max(60, base_targets[dept] + random.randint(-20,20))
            rate = random.uniform(0.86,1.06)
            if day in (12,13,38,39,67,68) and dept in ("Sales","Operations","Marketing"):
                rate -= 0.10
            completed = max(0, round(target*rate))
            pending = max(0, target-completed) + random.randint(0,5)
            sla = round(min(1.0,max(0.84,random.uniform(0.93,1.0) - (0.06 if rate < 0.90 else 0))),4)
            errors = random.randint(0,6)
            writer.writerow({"report_date":d.isoformat(),"department":dept,"tasks_target":target,
                "tasks_completed":completed,"pending_tasks":pending,"sla_target_pct":"0.9500",
                "sla_achieved_pct":f"{sla:.4f}","errors_reported":errors})
print(f"Generated {90*len(departments)} synthetic records at {out}")
