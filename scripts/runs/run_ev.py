"""Collect the EV project's saved query results (the CSVs in 'processed files/') for the portfolio card."""
import csv
from _common import project, save

d = project("Electric-Vehicle-Registration-Analysis") / "processed files"


def read(name):
    with open(d / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


models = [{"make": r["make"].title(), "model": r["model"].title().replace(" Ev", " EV"), "registrations": int(r["registered_vehicle"])}
          for r in read("high registration make, model.csv")]
counties = [{"county": r["county"], "make": r["Make"].title(), "cars": int(r["county_cars"])}
            for r in read("county_cars_top_10.csv")]
cities = [{"city": r["city"], "make": r["Make"].title(), "cars": int(r["city_cars"])}
          for r in read("city_cars_top_10.csv")]
save("ev.json", {"models": models, "counties": counties[:5], "cities": cities[:5]})
print(models[:5], counties[:3], cities[:3], sep="\n")
