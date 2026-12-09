"""Load the CycleIQ CSVs into SQLite and run the repository's 'Top Revenue Generating Hours'
and 'Seasonal Performance' queries (rental_data = both years + price from the cost table)."""
from _common import project, save
import json, sqlite3
import pandas as pd
from pathlib import Path
d = project("cycleiq-revenue-analytics-powerbi-mysql") / "dataset"
con = sqlite3.connect(":memory:")
r21 = pd.read_csv(d / "cycleiq_rental_data_2021.csv"); r22 = pd.read_csv(d / "cycleiq_rental_data_2022.csv")
costs = pd.read_csv(d / "cycleiq_operating_costs.csv")
r21.to_sql("cycleiq_rental_data_2021", con); r22.to_sql("cycleiq_rental_data_2022", con); costs.to_sql("cycleiq_operating_costs", con)
con.execute("""CREATE VIEW rental_data AS
  SELECT r.*, c.price FROM (SELECT * FROM cycleiq_rental_data_2021 UNION ALL SELECT * FROM cycleiq_rental_data_2022) r
  LEFT JOIN cycleiq_operating_costs c ON r.yr = c.yr""")
sql = (project("cycleiq-revenue-analytics-powerbi-mysql") / "database" / "revenue_queries.sql").read_text()
def block(title):
    part = sql.split(title, 1)[1]
    return part.split(";", 1)[0].replace("*/", "", 1)
hours = pd.read_sql(block("/* Top Revenue Generating Hours"), con).sort_values("hr")
season = pd.read_sql(block("/* Seasonal Performance Analysis"), con)
mix = pd.read_sql("SELECT rider_type, SUM(riders) riders FROM rental_data GROUP BY rider_type", con)
tot = pd.read_sql("SELECT SUM(riders) riders, SUM(riders*price) revenue, COUNT(*) n FROM rental_data", con).iloc[0]
out = {"rows": int(tot.n), "total_riders": int(tot.riders), "total_revenue": float(tot.revenue),
       "hours": hours[["hr","total_riders","revenue","revenue_rank"]].to_dict(orient="records"),
       "season": season.to_dict(orient="records"),
       "mix": {r.rider_type: int(r.riders) for r in mix.itertuples()}}
save("cycleiq.json", out, default=float)
print(out["rows"], out["total_riders"], round(out["total_revenue"]), out["mix"])
print(hours.sort_values("revenue_rank").head(6).to_string(index=False))
print(season.to_string(index=False))
