"""Re-run the Hydrostatic-bearing notebook's functions: evaluate the design point and
repeat the random-search and simulated-annealing experiments (21 runs each)."""
from _common import project, save
import ast, json, warnings
import numpy as np
from pathlib import Path
warnings.filterwarnings("ignore")
nb = json.load(open(project("Hydrostatic-Bearing") / "Hydrostatic-bearing.ipynb", encoding="utf-8"))
cells = {i: "".join(c["source"]) for i, c in enumerate(nb["cells"]) if c["cell_type"] == "code"}
ns = {}
for i in (1, 3, 5, 8):
    exec(cells[i], ns)
def defs_only(code):
    tree = ast.parse(code)
    tree.body = [n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.Import, ast.ImportFrom))]
    return compile(tree, "cell", "exec")
for i in (10, 11, 13):
    exec(defs_only(cells[i]), ns)
x = ns["x"]
design = {"f(x)": float(ns["f"](x))}
for k in range(1, 8):
    design[f"g{k}(x)"] = float(ns[f"g{k}"](x))
np.random.seed(7)
rs = [float(ns["random_search"](ns["sum_squared_error"], 10000, np.array([1,1,1,1]), np.array([16,16,16,16]), fargs=(x, x))[-1]) for _ in range(21)]
np.random.seed(7)
g = [ns[f"g{k}"] for k in range(1, 8)]
sa = [float(ns["sim_annealing"](g, np.array([1]), np.array([16]))[-1]) for _ in range(21)]
out = {"design_point": dict(zip(["Q (flow rate)", "R0 (recess radius)", "R (step radius)", "mu (viscosity)"], map(float, x))),
       "evaluation": design, "random_search_best": rs, "simulated_annealing_best": sa}
save("bearing.json", out)
print(json.dumps(design, indent=1))
print("RS  min/median/max:", min(rs), float(np.median(rs)), max(rs))
print("SA  min/median/max:", min(sa), float(np.median(sa)), max(sa))
