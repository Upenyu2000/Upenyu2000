"""Run the PeoplePulse model-building code from ibm-employee-attribution-prediction/main.py
without the Tkinter GUI, and save its real hold-out metrics and coefficients."""
from _common import project, save
import json, sys, types, re
from pathlib import Path
repo = project("ibm-employee-attribution-prediction")
src = (repo / "main.py").read_text(encoding="utf-8")
src = src.split("class PeoplePulseApp")[0]            # keep constants + build_model only
src = src.replace("import tkinter as tk\n", "").replace("from tkinter import filedialog, messagebox, ttk\n", "")
src = src.replace('Path(__file__).resolve().parent', f'Path(r"{repo}")')
ns = {"__name__": "peoplepulse_model"}
exec(compile(src, "main.py", "exec"), ns)
import pandas as pd
frame = pd.read_csv(ns["DATA_FILE"], encoding="utf-8-sig")
model, metrics = ns["build_model"](frame)
prep = model.named_steps["prepare"]
names = prep.get_feature_names_out()
coefs = model.named_steps["classifier"].coef_[0]
pairs = sorted(zip(names, coefs), key=lambda p: abs(p[1]), reverse=True)
out = {
    "rows": int(frame.shape[0]), "columns": int(frame.shape[1]),
    "attrition_rate": float((frame["Attrition"] == "Yes").mean()),
    "metrics": {k: float(v) for k, v in metrics.items()},
    "top_coefficients": [(n.replace("num__", "").replace("cat__", ""), float(c)) for n, c in pairs[:10]],
}
save("peoplepulse.json", out)
print(json.dumps(out, indent=1))
