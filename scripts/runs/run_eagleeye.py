"""Run Eagle Eye's detection services on the repository's bundled demo telemetry."""
from _common import project, save
import json, sys, os
from pathlib import Path
repo = project("Eagle-Eye-SOC-Platform")
sys.path.insert(0, str(repo))
os.chdir(repo)
from eagle_eye.services.common import load_records
from eagle_eye.services.siem import analyse_auth_records
from eagle_eye.services.active_directory import analyse_ad_records
from eagle_eye.services.azure import analyse_azure_records
from eagle_eye.services.phishing import analyse_message
results = []
r = analyse_auth_records(load_records(Path("demo/siem_events.json")), failure_threshold=3, window_seconds=120); results.append(r)
r = analyse_ad_records(load_records(Path("demo/ad_events.json")), ticket_burst_threshold=5, window_seconds=300); results.append(r)
r = analyse_azure_records(load_records(Path("demo/azure_activity.json"))); results.append(r)
raw = Path("demo/phishing_message.eml").read_text(encoding="utf-8", errors="ignore")
head, _, body = raw.partition("\n\n")
r, indicators = analyse_message(head, body); results.append(r)
out = []
for res in results:
    out.append({"module": res.module, "summary": res.summary,
                "findings": [{"title": f.title, "severity": f.severity} for f in res.findings]})
save("eagleeye.json", out, default=str)
for o in out:
    print(o["module"], o["summary"])
    for f in o["findings"]:
        print("   -", f["severity"], "|", f["title"])
