from pathlib import Path
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[1]
source = ROOT / "data" / "daily_department_performance.csv"
out = ROOT / "excel" / "Automated_MIS_Reporting_Workbook.xlsx"
df = pd.read_csv(source, parse_dates=["report_date"])
df["achievement_pct"] = df["tasks_completed"] / df["tasks_target"] * 100
df["sla_pct"] = df["sla_achieved_pct"] * 100
df["exception_flag"] = ((df["achievement_pct"] < 90) | (df["sla_achieved_pct"] < df["sla_target_pct"]) | (df["errors_reported"] >= 5))

wb = Workbook()
dash = wb.active
dash.title = "Dashboard"
navy = "17365D"
blue = "D9EAF7"
white = "FFFFFF"
def header(ws, row=1):
    for c in ws[row]:
        c.font = Font(bold=True, color=white)
        c.fill = PatternFill("solid", fgColor=navy)
        c.alignment = Alignment(horizontal="center")
def fit(ws):
    for col in ws.columns:
        letter = get_column_letter(col[0].column)
        ws.column_dimensions[letter].width = min(34, max(13, max(len(str(c.value or "")) for c in col) + 2))
    ws.freeze_panes = "A2"
# Dashboard
dash["A1"] = "AUTOMATED MIS REPORTING SYSTEM"
dash["A1"].font = Font(size=18, bold=True, color=navy)
dash["A2"] = "Synthetic practice dataset | 1 Jan–31 Mar 2026"
dash["A2"].font = Font(italic=True, color="666666")
kpis = [
    ("Reporting Records", len(df)),
    ("Departments", df["department"].nunique()),
    ("Tasks Target", int(df["tasks_target"].sum())),
    ("Tasks Completed", int(df["tasks_completed"].sum())),
    ("Achievement %", round(df["tasks_completed"].sum()/df["tasks_target"].sum()*100,2)),
    ("Pending Tasks", int(df["pending_tasks"].sum())),
    ("Average SLA %", round(df["sla_pct"].mean(),2)),
    ("Exception Records", int(df["exception_flag"].sum())),
]
for i,(label,value) in enumerate(kpis):
    r = 4 + (i//2)*3
    c = 1 + (i%2)*3
    dash.cell(r,c,label).font = Font(bold=True,color=navy)
    dash.cell(r+1,c,value).font = Font(size=16,bold=True)
    dash.cell(r+1,c).fill = PatternFill("solid",fgColor=blue)
dept = df.groupby("department",as_index=False).agg(tasks_target=("tasks_target","sum"),tasks_completed=("tasks_completed","sum"),pending_tasks=("pending_tasks","sum"),avg_sla_pct=("sla_pct","mean"),errors=("errors_reported","sum"),exception_records=("exception_flag","sum"))
dept["achievement_pct"] = (dept["tasks_completed"]/dept["tasks_target"]*100).round(2)
dept = dept[["department","tasks_target","tasks_completed","achievement_pct","pending_tasks","avg_sla_pct","errors","exception_records"]]
monthly = df.assign(month=df["report_date"].dt.to_period("M").astype(str)).groupby("month",as_index=False).agg(tasks_target=("tasks_target","sum"),tasks_completed=("tasks_completed","sum"),pending_tasks=("pending_tasks","sum"))
monthly["achievement_pct"] = (monthly["tasks_completed"]/monthly["tasks_target"]*100).round(2)
def add_df_sheet(name, data):
    ws=wb.create_sheet(name)
    ws.append(list(data.columns))
    for row in data.itertuples(index=False,name=None): ws.append(list(row))
    header(ws); fit(ws)
    return ws
raw = df.drop(columns=["achievement_pct","sla_pct","exception_flag"])
raw.insert(0,"report_date",raw.pop("report_date").dt.strftime("%Y-%m-%d"))
add_df_sheet("Daily_Data",raw)
ds=add_df_sheet("Department_Summary",dept)
ms=add_df_sheet("Monthly_Summary",monthly)
exc=df[df["exception_flag"]].copy()
exc["report_date"]=exc["report_date"].dt.strftime("%Y-%m-%d")
add_df_sheet("Exceptions",exc[["report_date","department","tasks_target","tasks_completed","achievement_pct","pending_tasks","sla_pct","errors_reported"]])
defs=pd.DataFrame([
("Achievement %","Tasks completed / tasks target × 100","Weighted by total targets"),
("Average SLA %","Average of daily SLA achieved percentage","Descriptive average"),
("Exception","Achievement <90%, SLA below 95% target, or errors >=5","Flag for review, not proof of cause"),
("Dataset","450 synthetic department-day rows","Not actual company or employee data")
],columns=["Metric","Definition","Notes"])
add_df_sheet("Metric_Definitions",defs)
# Department chart
chart=BarChart(); chart.type="bar"; chart.style=10; chart.title="Achievement by Department"; chart.y_axis.title="Department"; chart.x_axis.title="Achievement %"
chart.add_data(Reference(ds,min_col=4,min_row=1,max_row=ds.max_row),titles_from_data=True)
chart.set_categories(Reference(ds,min_col=1,min_row=2,max_row=ds.max_row)); chart.height=7; chart.width=13
dash.add_chart(chart,"A17")
# Monthly chart
chart2=LineChart(); chart2.title="Monthly Task Achievement"; chart2.y_axis.title="Tasks"; chart2.x_axis.title="Month"
chart2.add_data(Reference(ms,min_col=2,max_col=3,min_row=1,max_row=ms.max_row),titles_from_data=True)
chart2.set_categories(Reference(ms,min_col=1,min_row=2,max_row=ms.max_row)); chart2.height=7; chart2.width=13
dash.add_chart(chart2,"J17")
dash.column_dimensions["A"].width=25
dash.column_dimensions["D"].width=25
dash.sheet_view.showGridLines=False
for ws in wb.worksheets:
    if ws.title != "Dashboard":
        ws.sheet_view.showGridLines=False
        ws.auto_filter.ref=ws.dimensions
        for row in ws.iter_rows(min_row=2):
            for cell in row:
                if isinstance(cell.value,float): cell.number_format="0.00"
out.parent.mkdir(parents=True,exist_ok=True)
wb.save(out)
print(f"Created {out} ({out.stat().st_size} bytes)")
