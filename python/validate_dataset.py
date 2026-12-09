from pathlib import Path
import pandas as pd
p=Path(__file__).resolve().parents[1]/"data"/"daily_department_performance.csv"
df=pd.read_csv(p,parse_dates=["report_date"])
checks={"rows":len(df),"unique_date_department_pairs":df[["report_date","department"]].drop_duplicates().shape[0],"duplicates":df.duplicated(["report_date","department"]).sum(),"missing_cells":df.isna().sum().sum(),"departments":df.department.nunique(),"negative_numeric_values":(df.select_dtypes("number")<0).sum().sum()}
for k,v in checks.items(): print(f"{k}: {v}")
assert checks["rows"]==450 and checks["unique_date_department_pairs"]==450
assert checks["duplicates"]==0 and checks["missing_cells"]==0 and checks["departments"]==5
assert checks["negative_numeric_values"]==0
print("All dataset validation checks passed.")
