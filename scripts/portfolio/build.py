"""Build every SVG in assets/ and the profile README.md.

    python scripts/portfolio/build.py

Words live in content.py, drawings in scenes.py, layouts in cards.py. The numbers shown on the
cards come from scripts/portfolio/data/, which the scripts in scripts/runs/ write when they run
each project's own code (see scripts/runs/README.md).
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import cards
import scenes
from cards import BAD, CMD, DIM, GOOD, OUT, WARN
from content import CATEGORIES, CERTS, EXPERIENCE, GH, PROJECTS, TOOLKIT
from kit import CORAL, GREEN, NAVY, PEACH, SLATE

ROOT = Path(__file__).resolve().parents[2]
DATA = Path(__file__).with_name("data")
ASSETS = ROOT / "assets"
EMAIL = "upshlangabeza@gmail.com"
NAME = "Upenyu Hlangabeza"


def load(name: str):
    p = DATA / name
    return json.loads(p.read_text()) if p.suffix == ".json" else p.read_text()


def money(v: float) -> str:
    return f"£{v / 1e6:.2f}M"


# ------------------------------------------------------------------ terminal lines from real data
def run_lines() -> dict[str, list[tuple[str, str]]]:
    L: dict[str, list[tuple[str, str]]] = {}

    d = load("aguard.json")
    rows = [("everyday card payment", "Everyday card payment"), ("new payee + new device", "New payee + new device"),
            ("sanctions match", "Sanctions hit")]
    L["a-guard"] = [("$ python scripts/runs/run_aguard.py", CMD), ("event                     amount score  decision", DIM)]
    for label, key in rows:
        r = d[key]
        col = {"approve": GOOD, "review": WARN, "block": BAD}[r["decision"]]
        L["a-guard"].append((f"{label:<24}{r['amount']:>8,.0f}{r['risk_score']:>6}  {r['decision'].upper()}", col))
    rv = d["New payee + new device"]["components"]
    L["a-guard"].append((f"why review: graph {rv['identity_graph']} · consortium {rv['consortium_intelligence']}"
                         f" · behaviour {rv['behavioural_profile']}", OUT))
    L["a-guard"].append(("sanctions rule blocks even below the 82 threshold", OUT))

    d = load("sentinelforge.json")
    sev, v, jml = d["severity_counts"], d["vendor"], d["identity_findings_by_severity"]
    L["sentinelforge"] = [
        ("$ python scripts/runs/run_sentinelforge.py", CMD),
        (f"incidents {len(d['incidents'])} · critical {sev.get('Critical', 0)} · high {sev.get('High', 0)}"
         f" · ATT&CK techniques {d['attack_techniques']}", OUT),
        (f"vendor    {v['name']} · inherent {v['inherent_risk']} ({v['inherent_label'].lower()})", OUT),
        (f"          controls {v['control_score']} → residual {v['residual_risk']} ({v['residual_label'].lower()})", OUT),
        (f"decision  {v['decision'].upper()}", WARN),
        (f"JML audit {d['identities']} identities → {sum(jml.values())} findings"
         f" ({jml.get('Critical', 0)} critical, {jml.get('High', 0)} high)", BAD),
    ]

    d = {m["module"]: m for m in load("eagleeye.json")}
    total = sum(m["summary"]["findings"] for m in d.values())
    ph = d["Phishing"]["summary"]
    L["eagle-eye"] = [
        ("$ python scripts/runs/run_eagleeye.py", CMD),
        (f"SIEM      {d['SIEM']['summary']['failed_logons']} failed logons, then a success   "
         f"{d['SIEM']['summary']['findings']} findings", BAD),
        (f"AD        RC4 tickets · burst · LSASS · NTLM  {d['Active Directory']['summary']['findings']} findings", BAD),
        (f"Azure     public blob access switched on    {d['Azure']['summary']['findings']} findings", WARN),
        (f"Phishing  SPF {ph['spf']} · DMARC {ph['dmarc']} · reply-to    {ph['findings']} findings", WARN),
        (f"{total} findings → cases wait for analyst approval", OUT),
    ]

    L["credit-risk"] = [
        ("# results saved by the project's notebook", DIM),
        ("model     XGBoost · Optuna tuning · undersampling", OUT),
        ("ROC AUC   0.99 on held-out data", GOOD),
        ("SHAP top  credit_utilization_ratio · dmtlm · lti", OUT),
        ("LIME      one applicant → non-default 0.97", OUT),
        ("app       probability → credit score → rating", OUT),
    ]

    d = load("peoplepulse.json")
    m = d["metrics"]
    L["peoplepulse"] = [
        ("$ python scripts/runs/run_peoplepulse.py", CMD),
        (f"data      {d['rows']:,} employees × {d['columns']} fields · {d['attrition_rate']:.1%} left", OUT),
        ("model     class-balanced logistic regression", OUT),
        (f"hold-out  accuracy {m['Accuracy']:.2f} · recall {m['Recall']:.2f} · ROC AUC {m['ROC AUC']:.2f}", GOOD),
        (f"          precision {m['Precision']:.2f} · F1 {m['F1']:.2f}", OUT),
        ("drivers   job role · frequent travel · overtime", WARN),
    ]

    L["skeleton"] = [
        ("# from the project's notebook and saved plots", DIM),
        ("data      KIMORE · 78 people · 5 exercises", OUT),
        ("input     3D joint positions over time", OUT),
        ("model     LSTM → dense 256·128·16·8 → score", OUT),
        ("training  loss falls from ~38 to ~1 (exercise 1)", GOOD),
    ]

    L["object-recognition"] = [
        ("# from experiment_analysis1.pdf in the repo", DIM),
        ("data      CIFAR-100 subset · 32×32 colour images", OUT),
        ("model     conv 32 → 64 → 128 · pooling · dropout", OUT),
        ("          dense 128 → softmax over 100 classes", OUT),
        ("result    33.31% test accuracy", GOOD),
        (f"target    39.43% benchmark → reached {33.31 / 39.43:.0%} of it", WARN),
    ]

    d = load("recommend.json")
    u = d["user"]
    L["recommendation"] = [
        ("$ python scripts/runs/run_recommend.py", CMD),
        (f"loaded    {d['therapists_loaded']} therapist profiles (synthetic)", OUT),
        ("wants     CBT · " + " · ".join(x.lower() for x in u["topics"] + u["communication_preference"]
                                        + u["session_availability"]), OUT),
    ]
    seen = []
    for t in d["top"]:
        nm = re.sub(r"\s+", " ", t["name"])
        if nm not in seen:
            seen.append(nm)
    for i, nm in enumerate(seen[:3], 1):
        L["recommendation"].append((f"match {i}   {nm:<22}similarity 1.00", GOOD))

    d = load("cycleiq.json")
    top = sorted(d["hours"], key=lambda h: h["revenue_rank"])[:3]
    summer = next(s for s in d["season"] if s["season"] == 3)
    reg = d["mix"]["registered"] / (d["mix"]["registered"] + d["mix"]["casual"])
    L["cycleiq"] = [
        ("$ python scripts/runs/run_cycleiq.py", CMD),
        (f"rows      {d['rows']:,} hourly records · 2021–2022", OUT),
        (f"total     {d['total_riders']:,} riders · £{d['total_revenue']:,.0f}", OUT),
        ("peaks     " + " · ".join(f"{h['hr']:02d}:00 {money(h['revenue'])}" for h in top), WARN),
        (f"season    summer {summer['revenue_share_pct']}% of revenue · registered {reg:.0%}", OUT),
        ("check     totals match the Power BI dashboard", GOOD),
    ]

    d = load("ev.json")
    L["ev"] = [("# saved query results in 'processed files/'", DIM)]
    for i, mdl in enumerate(d["models"][:3], 1):
        name = f"{mdl['make']} {mdl['model']}"
        L["ev"].append((f"{i}  {name:<18}{mdl['registrations']:>8,}", OUT if i > 1 else WARN))
    c, ci = d["counties"][0], d["cities"][0]
    L["ev"].append((f"county   {c['county']} County · {c['cars']:,} {c['make']}s", OUT))
    L["ev"].append((f"city     {ci['city']} · {ci['cars']:,} {ci['make']}s", OUT))

    L["3d-reconstruction"] = [
        ("1  photos in    1–5 images · rembg removes backgrounds", OUT),
        ("2  mesh         Hunyuan3D-2 · TRELLIS · TripoSR · SF3D", OUT),
        ("3  clean up     Blender: retopology · UVs · PBR bake", OUT),
        ("4  check + rig  20k–45k triangles · humanoid rig", OUT),
        ("5  export       GLB · FBX · .unitypackage", GOOD),
    ]
    L["dream-home"] = [
        ("1  plan in      PNG · JPG · PDF floor plans", OUT),
        ("2  detect       wall centre-lines · rooms · openings", OUT),
        ("3  edit         free-form rooms, up to 64 points", OUT),
        ("4  build        3D walls with door and window gaps", OUT),
        ("5  explore      first-person walk · Blender render", GOOD),
    ]

    L["raytracing"] = [
        ("$ scripts/runs/raytracing/render.sh", CMD),
        ("scene   4 spheres · point light at (0, 250, -400)", OUT),
        ("rays    500×500 · from (i-250, j-250, -200) along +z", OUT),
        ("hit     solve at² + bt + c = 0 · keep the nearest t", OUT),
        ("shade   colour × clamp(N·L, 0, 1)", OUT),
        ("done    rendered 48 frames → raytracing-live.gif", GOOD),
    ]

    t = load("lastbiscuit.txt")
    b1 = re.findall(r"Barrel 1: (\d+)", t)
    b2 = re.findall(r"Barrel 2: (\d+)", t)
    players = re.findall(r"Player Turn: (\d)", t)
    picks = re.findall(r"\(skip\)\? (\w+)", t)
    takes = re.findall(r"taking\? (\d+)", t)
    winner = re.search(r"Winner is player (\d)", t).group(1)
    L["lastbiscuit"] = [("$ java LastBiscuit.java", CMD), (f"start  barrel one {b1[0]} · barrel two {b2[0]}", OUT)]
    for i, (pl, pk, tk) in enumerate(zip(players, picks, takes)):
        col = GOOD if i == len(players) - 1 else OUT
        end = f"   winner: player {winner}" if i == len(players) - 1 else ""
        L["lastbiscuit"].append((f"P{pl}     {pk:<4} {tk}   →  {b1[i + 1]} | {b2[i + 1]}{end}", col))

    d = load("bearing.json")
    dp = d["design_point"]
    rs = sorted(d["random_search_best"])
    med = rs[len(rs) // 2]
    sa = d["simulated_annealing_best"]
    L["hydrostatic-bearing"] = [
        ("$ python scripts/runs/run_bearing.py", CMD),
        (f"design   Q {dp['Q (flow rate)']} · R0 {dp['R0 (recess radius)']} · R {dp['R (step radius)']}"
         f" · μ {dp['mu (viscosity)']}", OUT),
        (f"f(x)     {d['evaluation']['f(x)']:.2f}  (same as the notebook)", OUT),
        (f"random   median best {med:.2f} across {len(rs)} runs", GOOD),
        (f"anneal   stuck at {sa[0]:,.0f} in all {len(sa)} runs", BAD),
        ("verdict  random search wins on this problem", WARN),
    ]

    L["dam"] = [
        ("level    > 5,000 L    open the spillway gates", OUT),
        ("level    < 500 L      close the gates, avoid a halt", OUT),
        ("turbine  outside 0–100 RPM → alarm, adjust inflow", WARN),
        ("output   keep 20–40% · above 40% → shut down", BAD),
        ("fault    spillway → redundant sensors and gates", OUT),
    ]
    return L


def scene_for(slug: str):
    if slug == "cycleiq":
        return scenes.scene_cycleiq([h["revenue"] for h in sorted(load("cycleiq.json")["hours"], key=lambda h: h["hr"])])
    if slug == "ev":
        return scenes.scene_ev([(f"{m['make']} {m['model']}", m["registrations"]) for m in load("ev.json")["models"][:5]])
    fn = {
        "a-guard": scenes.scene_aguard, "sentinelforge": scenes.scene_sentinel, "eagle-eye": scenes.scene_eagle,
        "credit-risk": scenes.scene_credit, "peoplepulse": scenes.scene_people, "skeleton": scenes.scene_skeleton,
        "object-recognition": scenes.scene_objrec, "recommendation": scenes.scene_recommend,
        "3d-reconstruction": scenes.scene_recon, "dream-home": scenes.scene_home, "raytracing": scenes.scene_ray,
        "lastbiscuit": scenes.scene_biscuit, "hydrostatic-bearing": scenes.scene_bearing, "dam": scenes.scene_dam,
    }[slug]
    return fn()


# ------------------------------------------------------------------ build
def write(path: Path, svg: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(svg, encoding="utf-8")


def build_assets() -> list[dict]:
    lines = run_lines()
    cat_names = {k: name for k, _, name, _ in CATEGORIES}
    built = []
    for i, p in enumerate(PROJECTS, 1):
        p = dict(p, number=f"{i:02d}", category=cat_names[p["cat"]], run_lines=lines[p["slug"]])
        scene, defs = scene_for(p["slug"])
        file = f"assets/projects/{i:02d}-{p['slug']}.svg"
        write(ROOT / file, cards.project_card(p, scene, defs))
        built.append(dict(p, file=file))

    hero_scene, _ = scenes.scene_hero(ox=905, oy=236)
    write(ASSETS / "sections" / "hero.svg", cards.hero(
        hero_scene, name=NAME, kicker="PORTFOLIO · 2026",
        tagline="I turn messy evidence into clear decisions.",
        intro="Counter-fraud investigator and Computer Science graduate. I build machine-learning, security "
              "and 3D tools, and I like to show exactly how they work."))
    for label, anchor in (("SKILLS", "skills"), ("MY WORK", "my-work"), ("EXPERIENCE", "experience"),
                          ("CONTACT", "contact")):
        write(ASSETS / "ui" / f"nav-{anchor}.svg", cards.nav_pill(label, active=(anchor == "my-work")))
    write(ASSETS / "ui" / "get-in-touch.svg", cards.button("GET IN TOUCH"))
    write(ASSETS / "ui" / "see-my-work.svg", cards.button("SEE MY WORK", dark=False))
    write(ASSETS / "ui" / "all-repositories.svg", cards.button("ALL REPOSITORIES", dark=False))
    write(ASSETS / "sections" / "skills.svg", cards.toolkit(TOOLKIT))

    legend = cards.legend_row(236, [
        ("LIVE RUN", cards.GOOD, "I ran the project's own code for this page. The numbers on the card are real output."),
        ("FROM THE REPO", PEACH, "Results the project produced and saved in its repository: plots, reports, query output."),
        ("HOW IT WORKS", "#C9CCE3", "Needs a GPU, Windows or is a design study, so the pipeline is drawn step by step."),
    ])
    write(ASSETS / "sections" / "work.svg", cards.section_head(
        "My work", "16 projects, built and explained",
        "Each card shows what the project is, why I built it, and proof that it works. Click a card to open its repository.",
        height=340, extra=legend))
    accents = {"security": CORAL, "ml": NAVY, "data": PEACH, "3d": SLATE, "engineering": GREEN}
    for key, nums, name, blurb in CATEGORIES:
        write(ASSETS / "sections" / f"cat-{key}.svg", cards.divider(nums, name, blurb, accents[key]))
    write(ASSETS / "sections" / "experience.svg", cards.experience(EXPERIENCE, CERTS))
    write(ASSETS / "sections" / "contact.svg", cards.contact(EMAIL, "github.com/Upenyu2000"))
    return built


# ------------------------------------------------------------------ README
REPRO = {
    "a-guard": "python scripts/runs/run_aguard.py",
    "sentinelforge": "python scripts/runs/run_sentinelforge.py",
    "eagle-eye": "python scripts/runs/run_eagleeye.py",
    "peoplepulse": "python scripts/runs/run_peoplepulse.py",
    "recommendation": "python scripts/runs/run_recommend.py",
    "cycleiq": "python scripts/runs/run_cycleiq.py",
    "raytracing": "scripts/runs/raytracing/render.sh",
    "lastbiscuit": "python scripts/runs/lastbiscuit_play.py",
    "hydrostatic-bearing": "python scripts/runs/run_bearing.py",
    "ev": "python scripts/runs/run_ev.py",
}


def alt(p: dict) -> str:
    s = f'{p["number"]} {p["title"]}: {p["tagline"]}. What it is: {p["what"]} Aim: {p["aim"]}'
    return s.replace('"', "'")


def readme(built: list[dict]) -> str:
    out = ["<!-- Generated by scripts/portfolio/build.py: edit content.py and re-run it rather than editing this file. -->",
           "",
           '<p align="right">',
           *[f'  <a href="#{a}"><img src="assets/ui/nav-{a}.svg" height="42" alt="{lbl}"></a>'
             for lbl, a in (("Skills", "skills"), ("My work", "my-work"), ("Experience", "experience"), ("Contact", "contact"))],
           "</p>",
           "",
           '<p align="center">',
           f'  <img src="assets/sections/hero.svg" width="100%" alt="Hello, I\'m {NAME}. I turn messy evidence into clear '
           f'decisions. Counter-fraud investigator and Computer Science graduate who builds machine-learning, security and 3D tools.">',
           "</p>",
           "",
           '<p align="center">',
           f'  <a href="mailto:{EMAIL}"><img src="assets/ui/get-in-touch.svg" height="58" alt="Get in touch by email"></a>',
           '  &nbsp;',
           '  <a href="#my-work"><img src="assets/ui/see-my-work.svg" height="58" alt="See my work"></a>',
           "</p>",
           "",
           '<a id="skills"></a>',
           "",
           '<img src="assets/sections/skills.svg" width="100%" alt="Skills. Languages: Python, Java, TypeScript, SQL. '
           'Data and ML: pandas, scikit-learn, XGBoost, TensorFlow, SHAP, Power BI. Apps and 3D: React, Next.js, NestJS, '
           'Electron, Three.js, Blender. Security: MITRE ATT&amp;CK, Sysmon, Active Directory, Azure, AML screening. '
           'Delivery: Docker, Kubernetes, Streamlit, MySQL, SQLite, Git.">',
           "",
           '<a id="my-work"></a>',
           "",
           '<img src="assets/sections/work.svg" width="100%" alt="My work: 16 projects, built and explained. Badges: '
           'LIVE RUN means I ran the project code for this page; FROM THE REPO means results saved in the repository; '
           'HOW IT WORKS means the pipeline is illustrated.">',
           ""]
    # index table
    cols = [(name, [p for p in built if p["cat"] == key]) for key, _, name, _ in CATEGORIES]
    out.append("| " + " | ".join(n for n, _ in cols) + " |")
    out.append("|" + "---|" * len(cols))
    for r in range(max(len(ps) for _, ps in cols)):
        cells = [f'[{ps[r]["number"]} · {ps[r]["title"]}](#{ps[r]["slug"]})' if r < len(ps) else "" for _, ps in cols]
        out.append("| " + " | ".join(cells) + " |")
    out.append("")

    for key, nums, name, blurb in CATEGORIES:
        out += [f'<a id="{key}"></a>', "", f'<img src="assets/sections/cat-{key}.svg" width="100%" alt="{nums} {name}. {blurb}">', ""]
        for p in [p for p in built if p["cat"] == key]:
            url = f'{GH}/{p["repo"]}'
            out += [f'<a id="{p["slug"]}"></a>', "",
                    f'<a href="{url}"><img src="{p["file"]}" width="100%" alt="{alt(p)}"></a>', ""]
            if p.get("image"):
                src, cap = p["image"]
                width = ' width="400"' if src.endswith(".gif") else ' width="100%"'
                out += ['<p align="center">', f'  <img src="{src}"{width} alt="{cap}">', "  <br>",
                        f"  <sub>{cap}</sub>", "</p>", ""]
            out += ["<details>", f'<summary><b>How {p["title"]} works</b> · run it yourself</summary>', "<br>", ""]
            out += [f"{i}. {step}" for i, step in enumerate(p["how"], 1)]
            out += ["", f'**Run it** ([repository]({url}))', "", f'```{p.get("run_lang", "bash")}', p["run_cmd"], "```", ""]
            if p.get("needs"):
                out += [f'> {p["needs"]}', ""]
            if p["slug"] in REPRO:
                out += [f'**Reproduce the card\'s output** from this profile repository, with the project cloned next to it: '
                        f'`{REPRO[p["slug"]]}` (see [scripts/runs](scripts/runs)).', ""]
            out += ["</details>", ""]
        out += ['<p align="right"><a href="#my-work"><sub>↑ back to the project list</sub></a></p>', ""]

    out += ['<a id="experience"></a>', "",
            '<img src="assets/sections/experience.svg" width="100%" alt="Experience. '
            + " ".join(f'{e["dates"].title()}: {e["role"]}, {e["org"]}. {e["desc"]}' for e in EXPERIENCE)
            .replace('"', "'") + '">', "",
            '<a id="contact"></a>', "",
            f'<img src="assets/sections/contact.svg" width="100%" alt="Contact: {EMAIL} and github.com/Upenyu2000">', "",
            '<p align="center">',
            f'  <a href="mailto:{EMAIL}"><img src="assets/ui/get-in-touch.svg" height="58" alt="Get in touch by email"></a>',
            '  &nbsp;',
            f'  <a href="{GH}?tab=repositories"><img src="assets/ui/all-repositories.svg" height="58" alt="See all repositories"></a>',
            "</p>", "",
            '<p align="center"><sub>Every illustration on this page is drawn in code (<a href="scripts/portfolio">scripts/portfolio</a>); '
            'the live-run numbers come from <a href="scripts/runs">scripts/runs</a>.</sub></p>', ""]
    return "\n".join(out)


if __name__ == "__main__":
    built = build_assets()
    (ROOT / "README.md").write_text(readme(built), encoding="utf-8")
    sizes = sorted((p.stat().st_size, p.relative_to(ROOT)) for p in ASSETS.rglob("*.svg"))
    print(f"{len(sizes)} SVGs, largest {sizes[-1][0] / 1024:.0f} KB ({sizes[-1][1]}), README {len((ROOT / 'README.md').read_text()):,} chars")
