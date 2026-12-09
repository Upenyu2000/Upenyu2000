# Live runs

These scripts run each project's **own code** and save the results that the portfolio cards show
(`scripts/portfolio/data/`). Nothing here changes the project repositories.

## Set up

Clone the projects next to this repository (or anywhere, and point `PROJECTS_DIR` at that folder):

```bash
mkdir projects && cd projects
for r in A-Guard-fincrime-platform SentinelForge Eagle-Eye-SOC-Platform ibm-employee-attribution-prediction \
         RecommendationEngine cycleiq-revenue-analytics-powerbi-mysql Electric-Vehicle-Registration-Analysis \
         Hydrostatic-Bearing RayTracing LastBiscuit; do
  git clone "https://github.com/Upenyu2000/$r.git"
done
export PROJECTS_DIR="$PWD"
```

You need Python 3.10+ with `numpy pandas scikit-learn pydantic matplotlib`, and Java 17+.

## Run

| Card | Command | What it runs |
|---|---|---|
| A-Guard | `python scripts/runs/run_aguard.py` | `services/ai` risk scoring on three synthetic events (a tiny stand-in replaces FastAPI's route decorators) |
| SentinelForge | `python scripts/runs/run_sentinelforge.py` | database, demo seed, vendor-risk and identity-audit services, in a temporary folder |
| Eagle Eye | `python scripts/runs/run_eagleeye.py` | the SIEM, Active Directory, Azure and phishing detection services on the repository's bundled demo telemetry |
| PeoplePulse | `python scripts/runs/run_peoplepulse.py` | the app's model code (everything before the Tkinter window) |
| Recommendation Engine | `python scripts/runs/run_recommend.py` | the notebook's recommender class with a sample user |
| CycleIQ | `python scripts/runs/run_cycleiq.py` | the repository's SQL on the two CSV years, in SQLite |
| EV Registration | `python scripts/runs/run_ev.py` | reads the query results saved in `processed files/` |
| Hydrostatic Bearing | `python scripts/runs/run_bearing.py` | the notebook's objective, constraints, random search and annealing cells |
| LastBiscuit | `python scripts/runs/lastbiscuit_play.py` | one scripted game of `LastBiscuit.java` through a pseudo-terminal |
| Ray Tracer | `scripts/runs/raytracing/render.sh` | `SphereRenderer`'s pixel loop, headless, with the project's `Sphere` and `Vector` classes |

Then rebuild the page with `python scripts/portfolio/build.py` (and `python scripts/portfolio/outputs.py`
for the framed images).
