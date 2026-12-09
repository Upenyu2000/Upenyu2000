"""Run A-Guard's AI risk-scoring service (services/ai/app/main.py) on three synthetic
payment events. FastAPI is not installed here, so a tiny stand-in provides the route
decorators; the scoring code itself runs unchanged."""
from _common import project, save
import json, sys, types
from pathlib import Path
fastapi = types.ModuleType("fastapi")
class _App:
    def __init__(self, *a, **k): pass
    def _route(self, *a, **k):
        return lambda fn: fn
    get = post = put = delete = patch = _route
fastapi.FastAPI = _App
sys.modules["fastapi"] = fastapi
sys.path.insert(0, str(project("A-Guard-fincrime-platform")))
from services.ai.app.main import BehaviourSignals, ScoreRequest, score
scenarios = {
    "Everyday card payment": ScoreRequest(event_type="transaction", amount=42, channel="mobile",
        signals=BehaviourSignals(amount_zscore=0.3, velocity_5m=1, velocity_24h=3, device_reputation=8, ip_risk=6,
                                 behavior_deviation=5, account_age_days=900)),
    "New payee + new device": ScoreRequest(event_type="transaction", amount=2400, channel="web",
        signals=BehaviourSignals(amount_zscore=3.6, velocity_5m=4, velocity_24h=11, device_age_hours=2, device_reputation=88,
                                 ip_risk=84, email_risk=70, phone_risk=55, behavior_deviation=92, beneficiary_risk=90,
                                 graph_risk=88, consortium_hits=2, blacklist_confidence=62, aml_risk=45, account_age_days=10,
                                 failed_logins_10m=4)),
    "Sanctions hit": ScoreRequest(event_type="transaction", amount=6900, channel="mobile",
        signals=BehaviourSignals(amount_zscore=4.8, velocity_5m=7, velocity_24h=19, device_reputation=76, ip_risk=72,
                                 graph_risk=84, beneficiary_risk=88, consortium_hits=2, blacklist_confidence=91,
                                 aml_risk=95, sanctions_hit=True)),
}
out = {}
for name, req in scenarios.items():
    r = score(req)
    out[name] = {"amount": req.amount, "risk_score": r["risk_score"], "risk_level": r["risk_level"],
                 "decision": r["decision"], "components": r["component_scores"],
                 "top_factors": [f["feature"] for f in r["explainability"]["top_factors"][:3]]}
save("aguard.json", out)
print(json.dumps(out, indent=1))
