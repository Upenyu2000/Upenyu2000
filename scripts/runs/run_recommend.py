"""Run the TherapistRecommendationSystem class from RecommendationEngine's notebook
(GUI class skipped) against the repository's therapist data and a sample user."""
from _common import project, save
import json, sys, types
from pathlib import Path
# The notebook imports tkinter for its GUI; stub it so the engine class can load headlessly.
tk = types.ModuleType("tkinter")
for sub in ("filedialog", "messagebox", "ttk", "scrolledtext"):
    setattr(tk, sub, types.SimpleNamespace(showerror=print, showinfo=print, showwarning=print))
sys.modules["tkinter"] = tk
nb = json.load(open(project("RecommendationEngine") / "recommendation model.ipynb", encoding="utf-8"))
cells = ["".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "code"]
ns = {"__name__": "recommender"}
exec(cells[0], ns)          # imports
exec(cells[1], ns)          # TherapistRecommendationSystem
engine = ns["TherapistRecommendationSystem"]()
n = engine.load_therapist_data(str(project("RecommendationEngine") / "Models" / "therapist_data.json"))
user = {
    "therapy_style": ["Cognitive-Behavioral Therapy (CBT)"],
    "topics": ["Anxiety"],
    "communication_preference": ["Video Calls"],
    "session_availability": ["Weekday Evenings"],
}
matches = engine.recommend_therapists(user)
scored = []
for t in matches:
    s = engine.calculate_similarity_score(user, t) if hasattr(engine, "calculate_similarity_score") else None
    scored.append({"name": t.get("Name"), "score": s, "style": t.get("therapy_style"),
                   "topics": t.get("topics"), "comm": t.get("communication_preference"),
                   "availability": t.get("session_availability")})
scored.sort(key=lambda r: (r["score"] or 0), reverse=True)
out = {"therapists_loaded": n, "user": user, "matches": len(matches), "top": scored[:5]}
save("recommend.json", out)
print(json.dumps(out, indent=1)[:2500])
