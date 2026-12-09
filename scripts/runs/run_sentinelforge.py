"""Run SentinelForge's backend (database, demo seed, vendor-risk and identity audit services)
outside Streamlit, in a scratch working directory so the repository is untouched."""
from _common import project, save
import json, os, sys, tempfile
from collections import Counter
from pathlib import Path
repo = project("SentinelForge")
sys.path.insert(0, str(repo))
os.chdir(tempfile.mkdtemp(prefix="sentinelforge-"))
from src.database import initialise, rows
from src.seed import seed_demo
from src.services import run_identity_audit, risk_label
initialise(); seed_demo()
incidents = rows("SELECT case_id,title,severity,status FROM incidents")
attack = rows("SELECT technique_id, technique FROM attack_map")
vendor = rows("SELECT name,inherent_risk,control_score,residual_risk,decision FROM vendors")[0]
findings = run_identity_audit()
ids = rows("SELECT COUNT(*) AS n FROM identities")[0]["n"]
out = {
    "incidents": [dict(i) for i in incidents],
    "severity_counts": Counter(i["severity"] for i in incidents),
    "attack_techniques": len(attack),
    "vendor": dict(vendor) | {"residual_label": risk_label(vendor["residual_risk"]), "inherent_label": risk_label(vendor["inherent_risk"])},
    "identities": ids,
    "identity_findings": Counter(f["finding_type"] for f in findings),
    "identity_findings_by_severity": Counter(f["severity"] for f in findings),
}
save("sentinelforge.json", out, default=dict)
print(json.dumps(out, indent=1, default=dict))
