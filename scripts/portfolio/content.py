"""All words on the page: projects, toolkit, experience. Numbers in run_lines come from real runs (see build.py)."""
from __future__ import annotations

GH = "https://github.com/Upenyu2000"

CATEGORIES = [
    ("security", "01 – 03", "Security & financial crime", "Fraud, AML and SOC tools built from investigator experience."),
    ("ml", "04 – 08", "Machine learning & AI", "Models that predict, explain and recommend."),
    ("data", "09 – 10", "Data & business intelligence", "SQL and dashboards that answer business questions."),
    ("3d", "11 – 14", "3D, graphics & games", "From ray maths to rigged characters and walkable homes."),
    ("engineering", "15 – 16", "Engineering & safety-critical", "Optimisation and fail-safe control design."),
]

# kind: LIVE RUN (I executed the project's code for this page), FROM THE REPO (results the project saved),
#       HOW IT WORKS (needs a GPU / desktop app / is a design study, so the pipeline is illustrated).
PROJECTS = [
    dict(
        slug="a-guard", cat="security", repo="A-Guard-fincrime-platform",
        title="A-Guard", tagline="Financial-crime intelligence in one place",
        what="A platform that scores payments, logins, devices and payees across five risk signals, links related "
             "accounts in an entity graph and turns alerts into investigation cases.",
        aim="Give fraud and AML investigators one explainable view instead of scattered tools, with people making the final call.",
        tech=["Next.js", "NestJS", "TypeScript", "Python", "WebSockets", "Kubernetes"],
        kind="LIVE RUN", run_title="services/ai · risk scoring",
        how=[
            "Transaction, login, device and beneficiary events arrive through the NestJS API and WebSocket gateway.",
            "The Python AI service scores each event with five signals: ML anomaly, behavioural profile, identity graph, consortium intelligence and AML/sanctions screening.",
            "The combined score maps to a risk level and a decision (approve, review or block); a sanctions match blocks regardless of the score.",
            "Alerts carry their top contributing factors, so an investigator can see why, link related entities and open a case.",
        ],
        run_cmd="git clone https://github.com/Upenyu2000/A-Guard-fincrime-platform.git\ncd A-Guard-fincrime-platform\nnpm ci\n# then follow the README to start the web app, API and AI service",
    ),
    dict(
        slug="sentinelforge", cat="security", repo="SentinelForge",
        title="SentinelForge", tagline="From raw evidence to a risk decision",
        what="A security workbench that builds incident timelines mapped to MITRE ATT&CK, scores third-party vendor "
             "risk and audits joiner-mover-leaver access, then writes report packs.",
        aim="Show the full analyst journey: what happened, which controls failed, what risk remains and what leaders should decide.",
        tech=["Python", "Streamlit", "SQLite", "Docker", "MITRE ATT&CK"],
        kind="LIVE RUN", run_title="sentinelforge · synthetic data",
        how=[
            "Safe synthetic data seeds a SQLite database with incidents, evidence, vendors and identities.",
            "The SOC module rebuilds each incident as a timeline with indicators of compromise and ATT&CK techniques.",
            "Vendor risk weighs inherent risk against control strength to give a residual score and a decision.",
            "The identity audit flags leavers still enabled, movers keeping old access, stale accounts and missing MFA.",
        ],
        run_cmd="git clone https://github.com/Upenyu2000/SentinelForge.git\ncd SentinelForge\ncp .env.example .env\ndocker compose up --build   # then open http://localhost:8501",
    ),
    dict(
        slug="eagle-eye", cat="security", repo="Eagle-Eye-SOC-Platform",
        title="Eagle Eye", tagline="A blue-team desk for Windows and Azure",
        what="A Windows desktop SOC tool that checks sign-in logs, Active Directory and Sysmon events, Azure activity "
             "and suspicious emails, then scores each finding and opens cases.",
        aim="Practise the whole defensive chain, from telemetry to case, with every remediation step under analyst control.",
        tech=["Python", "PySide6", "Sysmon", "Active Directory", "Azure"],
        kind="LIVE RUN", run_title="eagle-eye · detection modules",
        how=[
            "SIEM detection looks for repeated Windows logon failures (event 4625) and a success that follows them.",
            "Active Directory defence hunts for RC4 Kerberos tickets, ticket bursts, LSASS access and privileged NTLM logons.",
            "Azure monitoring flags storage made publicly readable; phishing analysis checks SPF, DKIM, DMARC, reply-to and links.",
            "Findings are scored and grouped into cases; any response action needs an analyst's approval.",
        ],
        run_cmd="git clone https://github.com/Upenyu2000/Eagle-Eye-SOC-Platform.git\ncd Eagle-Eye-SOC-Platform\nSet-ExecutionPolicy -Scope Process Bypass\n.\\scripts\\install_windows.ps1\n.\\run_eagle_eye.bat",
        run_lang="powershell",
    ),
    dict(
        slug="credit-risk", cat="ml", repo="Credit-Risk-Modeling-Monte-Carlo",
        title="Credit Risk Model", tagline="Explainable default prediction for lenders",
        what="A lending model that predicts the chance a borrower defaults, turns it into a credit score and rating, "
             "and explains each decision with SHAP and LIME in a Streamlit app.",
        aim="Flag risky borrowers consistently without wrongly rejecting good ones, even when defaults are rare.",
        tech=["Python", "XGBoost", "Optuna", "SHAP", "LIME", "Streamlit"],
        kind="FROM THE REPO", run_title="notebook results",
        how=[
            "Borrower, loan and bureau data are cleaned and turned into features such as loan-to-income and credit utilisation.",
            "Because defaults are rare, the training data is rebalanced by undersampling before model comparison.",
            "XGBoost tuned with Optuna gave the best separation (ROC AUC 0.99 on held-out data).",
            "SHAP shows which features drive risk overall; LIME explains a single applicant's score.",
        ],
        run_cmd="git clone https://github.com/Upenyu2000/Credit-Risk-Modeling-Monte-Carlo.git\ncd Credit-Risk-Modeling-Monte-Carlo\npip install -r requirements.txt\nstreamlit run app.py",
        image=("assets/outputs/credit-risk-results.png", "ROC curve and SHAP summary, as saved by the project's notebook."),
    ),
    dict(
        slug="peoplepulse", cat="ml", repo="ibm-employee-attribution-prediction",
        title="PeoplePulse", tagline="Spotting attrition risk early and fairly",
        what="A desktop HR analytics app built on the IBM attrition dataset, with workforce dashboards, explainable "
             "risk scores, what-if retention scenarios and batch CSV scoring.",
        aim="Help HR teams understand why people leave and start supportive conversations sooner, as advice, not proof.",
        tech=["Python", "scikit-learn", "pandas", "Tkinter", "Windows app"],
        kind="LIVE RUN", run_title="peoplepulse · model training",
        how=[
            "The 1,470-row IBM HR dataset is validated against a schema before use.",
            "Numbers are scaled and categories one-hot encoded inside a scikit-learn pipeline.",
            "A class-balanced logistic regression is trained and checked on a hold-out set.",
            "Its coefficients become plain-language drivers, and what-if scenarios show which changes lower risk.",
        ],
        run_cmd="git clone https://github.com/Upenyu2000/ibm-employee-attribution-prediction.git\ncd ibm-employee-attribution-prediction\nSet-ExecutionPolicy -Scope Process Bypass\n.\\scripts\\install_windows.ps1\n.\\run_windows.bat",
        run_lang="powershell",
    ),
    dict(
        slug="skeleton", cat="ml", repo="HumanSkeletonAnalysis",
        title="Human Skeleton Analysis", tagline="Scoring rehab exercises from 3D movement",
        what="A deep-learning study on the KIMORE dataset (78 people, 5 rehabilitation exercises) that feeds 3D joint "
             "positions over time into an LSTM to predict exercise-quality scores.",
        aim="Test whether movement over time can support objective, remote physiotherapy feedback.",
        tech=["Python", "TensorFlow", "Keras", "LSTM", "pandas"],
        kind="FROM THE REPO", run_title="notebook results",
        how=[
            "Each recording becomes a sequence of 3D joint positions; constant confidence columns are dropped.",
            "Sequences are scaled and split into training, validation and test sets per exercise.",
            "An LSTM reads the movement over time, then dense layers (256 → 128 → 16 → 8) output a quality score.",
            "Training and validation loss fall together for each exercise (plots below).",
        ],
        run_cmd="git clone https://github.com/Upenyu2000/HumanSkeletonAnalysis.git\ncd HumanSkeletonAnalysis\njupyter notebook lstm_boiler.ipynb",
        image=("assets/outputs/skeleton-results.png", "Training vs validation loss for exercise 1, and left-arm joint movement over time."),
    ),
    dict(
        slug="object-recognition", cat="ml", repo="Object-Recognition",
        title="Object Recognition", tagline="A CNN that sorts tiny images into 100 classes",
        what="A convolutional neural network for a CIFAR-100 subset of 32×32 colour images: three convolution and "
             "pooling blocks with dropout lead to a dense layer and a 100-way softmax.",
        aim="Get as close as possible to the 39.43% benchmark for this subset and learn how depth and dropout matter.",
        tech=["Python", "TensorFlow", "Keras", "NumPy", "Matplotlib"],
        kind="REPORTED RESULT", run_title="experiment report",
        how=[
            "Images and fine labels are loaded from NumPy arrays and reshaped to 32×32×3.",
            "Three blocks of convolution (32, 64, 128 filters), max-pooling and dropout learn visual features.",
            "A 128-unit dense layer and a 100-way softmax choose the class.",
            "The model is trained with Adam and evaluated on the test images; results are in the experiment report.",
        ],
        run_cmd="git clone https://github.com/Upenyu2000/Object-Recognition.git\ncd Object-Recognition\njupyter notebook object_recognition.ipynb",
    ),
    dict(
        slug="recommendation", cat="ml", repo="RecommendationEngine",
        title="Recommendation Engine", tagline="Matching people with the right therapist",
        what="A recommender that turns therapy style, topics, contact preference and availability into text features "
             "and ranks therapist profiles by cosine similarity, with a desktop interface.",
        aim="Make finding suitable mental-health support quicker by showing the closest matches first.",
        tech=["Python", "scikit-learn", "pandas", "Tkinter", "Jupyter"],
        kind="LIVE RUN", run_title="recommendation model.ipynb",
        how=[
            "Therapist profiles (synthetic data) are converted from CSV into JSON records.",
            "Each profile and the user's preferences become a bag-of-words vector with CountVectorizer.",
            "Cosine similarity ranks every therapist against the user's preferences.",
            "The desktop app shows the top matches with their style, topics, contact methods and availability.",
        ],
        run_cmd="git clone https://github.com/Upenyu2000/RecommendationEngine.git\ncd RecommendationEngine\npip install -r requirements.txt\njupyter notebook \"recommendation model.ipynb\"",
    ),
    dict(
        slug="cycleiq", cat="data", repo="cycleiq-revenue-analytics-powerbi-mysql",
        title="CycleIQ Revenue Analytics", tagline="When do bike rentals actually make money?",
        what="Revenue analytics for a bike-rental business: MySQL queries over two years of hourly rentals feed a "
             "Power BI dashboard of peak hours, seasons and rider mix, plus a pricing report.",
        aim="Find the hours and seasons that drive revenue and support a data-led pricing strategy.",
        tech=["MySQL", "CTEs", "Window functions", "Power BI", "Power Query"],
        kind="LIVE RUN", run_title="repo SQL · 34,758 hourly rows",
        how=[
            "Hourly rental records for 2021 and 2022 are loaded into MySQL with a data dictionary.",
            "SQL with joins, CTEs and window functions ranks revenue by hour, season and rider type.",
            "Power BI turns the results into a dashboard of demand, profit and seasonality.",
            "An executive pricing report turns the findings into pricing recommendations.",
        ],
        run_cmd="git clone https://github.com/Upenyu2000/cycleiq-revenue-analytics-powerbi-mysql.git\ncd cycleiq-revenue-analytics-powerbi-mysql\n# load dataset/*.csv into MySQL, run the scripts in database/, open dashboard/ in Power BI",
        image=("assets/outputs/cycleiq-dashboard.png", "The project's Power BI dashboard (2021 view)."),
    ),
    dict(
        slug="ev", cat="data", repo="Electric-Vehicle-Registration-Analysis",
        title="EV Registration Analysis", tagline="Where electric cars are taking over",
        what="A SQL study of Washington State electric-vehicle registrations that ranks the most registered makes and "
             "models and maps demand by county and city.",
        aim="Show which models lead adoption and where demand is concentrated, to inform charging and planning.",
        tech=["SQL", "MySQL", "Geospatial queries", "Charts"],
        kind="FROM THE REPO", run_title="processed query results",
        how=[
            "The state registration dataset is loaded into MySQL.",
            "Queries count registrations by make and model, by model year and by vehicle type.",
            "Geospatial grouping ranks counties and cities by the number of registered EVs.",
            "Results are exported as CSV files and charted.",
        ],
        run_cmd="git clone https://github.com/Upenyu2000/Electric-Vehicle-Registration-Analysis.git\ncd Electric-Vehicle-Registration-Analysis\n# load dataset/ into MySQL, then run Geospatial_Analysis_of_Vehicle_Registrations.sql",
    ),
    dict(
        slug="3d-reconstruction", cat="3d", repo="3D_Modelling",
        title="3D Human Reconstruction", tagline="From a few photos to a rigged game character",
        what="A local-first Electron and Python app that rebuilds a 3D human from 1–5 photos, cleans it in Blender, "
             "rigs it and exports GLB, FBX and Unity packages.",
        aim="Cut the hours between a character reference and a rigged, game-ready model, without leaving your machine.",
        tech=["Python", "Electron", "React", "Three.js", "Blender", "CUDA"],
        kind="HOW IT WORKS", run_title="reconstruction pipeline",
        how=[
            "Upload 1–5 reference photos; backgrounds are removed locally with rembg.",
            "A local CUDA model (Hunyuan3D-2, TRELLIS, TripoSR or SF3D) or an API generates the raw mesh.",
            "Blender runs headless to clean up, retopologise to 20k–45k triangles, unwrap UVs, bake textures and rig.",
            "The result is checked, previewed in Three.js and exported as GLB, FBX and a Unity package.",
        ],
        run_cmd="git clone https://github.com/Upenyu2000/3D_Modelling.git\ncd 3D_Modelling\n# Python 3.11+, Node 20+, Blender 4.x and an NVIDIA GPU\nnpm install\nnpm run dev",
        needs="Needs an NVIDIA GPU, Blender 4 and model weights, so it is illustrated here rather than run.",
    ),
    dict(
        slug="dream-home", cat="3d", repo="architecture_modelling",
        title="Dream Home Visualizer", tagline="Floor plans you can walk through",
        what="A Windows desktop app that turns PNG, JPG or PDF floor plans into editable rooms and 3D walls with real "
             "door and window openings, then lets you walk through in first person.",
        aim="Let homeowners and designers see and test a space in 3D before anything is built.",
        tech=["Electron", "Python", "Three.js", "Blender", "ONNX"],
        kind="HOW IT WORKS", run_title="plan → 3D pipeline",
        how=[
            "A floor plan image or PDF is cleaned so text and furniture symbols do not become walls.",
            "Wall centre-lines and rooms are detected (optionally with a local ONNX segmentation model).",
            "Rooms become editable polygons of up to 64 points; walls are rebuilt with door and window gaps.",
            "Three.js shows a live cutaway and a first-person walkthrough; Blender produces final renders.",
        ],
        run_cmd="git clone https://github.com/Upenyu2000/architecture_modelling.git\ncd architecture_modelling\npython -m venv backend\\.venv\nbackend\\.venv\\Scripts\\Activate.ps1\npip install -r backend\\requirements.txt\nnpm install\nnpm run dev",
        run_lang="powershell",
        needs="A Windows desktop app with Blender rendering, so the pipeline is illustrated here.",
    ),
    dict(
        slug="raytracing", cat="3d", repo="RayTracing",
        title="Ray Tracer", tagline="Lighting spheres one ray at a time",
        what="A Java ray tracer that sends a ray through every pixel, finds the nearest sphere by solving the "
             "ray–sphere equation and shades it by the angle to a point light.",
        aim="Understand the maths behind 3D rendering by building it from first principles, without a graphics engine.",
        tech=["Java", "JavaFX", "Vector maths", "Maven"],
        kind="LIVE RUN", run_title="SphereRenderer · headless",
        how=[
            "For each pixel, a ray starts at (i − 250, j − 250, −200) and travels along the z-axis.",
            "For each sphere, solve a·t² + b·t + c = 0; the smallest positive t is the nearest hit.",
            "The surface normal at the hit point is compared with the direction to the light (N·L).",
            "The sphere's colour is scaled by N·L, giving smooth diffuse shading.",
        ],
        run_cmd="git clone https://github.com/Upenyu2000/RayTracing.git\ncd RayTracing\n# open in IntelliJ with JavaFX 17+ and run Main",
        image=("assets/outputs/raytracing-live.gif", "Rendered by the project's own SphereRenderer maths, one frame per light position."),
    ),
    dict(
        slug="lastbiscuit", cat="3d", repo="LastBiscuit",
        title="LastBiscuit", tagline="A two-barrel strategy game in the terminal",
        what="A turn-based Java console game: players take biscuits from barrel one, barrel two or both, or skip a "
             "turn. Whoever takes the last biscuit wins.",
        aim="Practise clean turn logic, game state and input validation in Java.",
        tech=["Java", "Maven", "Console I/O"],
        kind="LIVE RUN", run_title="java LastBiscuit",
        how=[
            "Both barrels start with a set number of biscuits and players alternate turns.",
            "A player picks barrel one, barrel two or both (taking the same number from each), or skips.",
            "Input is checked so only whole numbers are accepted as a move.",
            "The player who empties the last barrel wins.",
        ],
        run_cmd="git clone https://github.com/Upenyu2000/LastBiscuit.git\ncd LastBiscuit\njava src/main/java/com/example/lastbiscuit/LastBiscuit.java",
    ),
    dict(
        slug="hydrostatic-bearing", cat="engineering", repo="Hydrostatic-Bearing",
        title="Hydrostatic Bearing", tagline="Designing a bearing that wastes less power",
        what="An engineering optimisation that sizes a hydrostatic thrust bearing (flow rate, recess radius, step "
             "radius, oil viscosity) to minimise power loss under seven design constraints.",
        aim="Compare random search and simulated annealing on a real constrained design problem.",
        tech=["Python", "NumPy", "Matplotlib", "Optimisation", "Jupyter"],
        kind="LIVE RUN", run_title="Hydrostatic-bearing.ipynb",
        how=[
            "The design variables are flow rate Q, recess radius R₀, step radius R and viscosity μ.",
            "The objective f(x) adds pumping power to friction loss; constraints g₁…g₇ cover load capacity, inlet pressure, temperature rise, film thickness, geometry, exit loss and contact pressure.",
            "Random search samples many designs and keeps the best feasible one; simulated annealing explores nearby designs and sometimes accepts worse ones to escape local minima.",
            "On this problem's very wide value ranges, random search found good designs while annealing stalled, as the notebook concludes.",
        ],
        run_cmd="git clone https://github.com/Upenyu2000/Hydrostatic-Bearing.git\ncd Hydrostatic-Bearing\njupyter notebook Hydrostatic-bearing.ipynb",
    ),
    dict(
        slug="dam", cat="engineering", repo="Zimbabwe-Dam-critical-system",
        title="Zimbabwe Dam System", tagline="Safety-critical control for a hydropower station",
        what="A risk assessment and control design for a hydropower station modelled on the Three Gorges Dam, covering "
             "water level, turbine speed, power output and spillway failure.",
        aim="Set clear thresholds and fail-safe responses that prevent floods, blackouts and equipment damage.",
        tech=["Safety-critical design", "Risk assessment", "Control logic"],
        kind="HOW IT WORKS", run_title="control rules",
        how=[
            "Water above 5,000 litres is a flood risk, so the spillway gates open automatically.",
            "Below 500 litres the gates close automatically, to avoid a halt and load shedding.",
            "Turbine speed outside 0–100 RPM raises an alarm and the water inflow is adjusted.",
            "Output is held between 20% and 40%; above 40% the station shuts down automatically. A spillway fault switches to redundant sensors and gates.",
        ],
        run_cmd="git clone https://github.com/Upenyu2000/Zimbabwe-Dam-critical-system.git\n# the design and risk assessment are in \"Zimbabwe Dam critical system.pdf\"",
        needs="A design study (PDF), so the control logic is animated instead of run.",
    ),
]

TOOLKIT = [
    ("Languages", "#E7472B", ["Python", "Java", "TypeScript", "SQL"]),
    ("Data & ML", "#2F355C", ["pandas", "scikit-learn", "XGBoost", "TensorFlow", "SHAP", "Power BI"]),
    ("Apps & 3D", "#F6BD8F", ["React", "Next.js", "NestJS", "Electron", "Three.js", "Blender"]),
    ("Security", "#485273", ["MITRE ATT&CK", "Sysmon", "Active Directory", "Azure", "AML screening"]),
    ("Delivery", "#3E863D", ["Docker", "Kubernetes", "Streamlit", "MySQL", "SQLite", "Git"]),
]

EXPERIENCE = [
    dict(dates="JAN 2026 – NOW", now=True, role="Executive Officer, Counter-Fraud Investigation",
         org="Department for Work and Pensions (DWP)",
         desc="Investigating suspected benefit fraud end to end: triaging referrals, gathering evidence from banks, "
              "employers and councils, interviewing under caution and building case files.",
         skills=["evidence analysis", "interviews under caution", "case management", "financial enquiries", "report writing"],
         tools=["Python", "MySQL", "Power BI"],
         projects=["A-Guard", "SentinelForge", "Eagle Eye", "Credit Risk Model", "PeoplePulse", "CycleIQ",
                   "Dream Home Visualizer", "3D Human Reconstruction"]),
    dict(dates="APR 2025 – JAN 2026", role="Claims Handler · Desk Investigator", org="Allied Universal",
         desc="Investigated housing, gadget and pet insurance claims, assessed vehicle damage from photos and video, "
              "valued repairs and total losses, and approved payments through the payment system, including vehicle purchases.",
         skills=["claims investigation", "damage assessment", "repair estimates", "total-loss valuation",
                 "payment approvals", "vehicle-purchase payments", "material sourcing"],
         tools=["claims & payment systems", "CAP valuation software", "Glass's Guide"]),
    dict(dates="SEP 2023 – MAR 2025", role="Machine Learning Engineer", org="Cognix",
         desc="Planned and delivered machine-learning projects: timelines and deliverables, budgets, team "
              "coordination and costed client proposals.",
         skills=["ML delivery", "project planning", "budget management", "team leadership", "client proposals"],
         tools=["Python", "Azure SQL", "AWS S3", "AWS EC2"],
         projects=["Recommendation Engine", "EV Registration Analysis", "Zimbabwe Dam System"]),
    dict(dates="SEP 2024 – JAN 2025", role="Customer Service Representative", org="Foundever",
         desc="Front-line customer support: resolving queries clearly and quickly and keeping accurate records.",
         skills=["clear communication", "problem solving", "accurate records"]),
    dict(dates="2020 – 2024", role="BSc (Hons) Computer Science",
         org="Swansea University · IT Support (Service Desk) · Student Ambassador",
         desc="Computer graphics, machine learning, optimisation and software engineering, while working in IT "
              "support on the university's service desk.",
         skills=["computer graphics", "machine learning", "optimisation", "IT service desk support"],
         tools=["Java", "Python"],
         projects=["Ray Tracer", "LastBiscuit", "Object Recognition", "Human Skeleton Analysis", "Hydrostatic Bearing"]),
]

CERTS = ["Accredited Counter Fraud Investigation Programme · 2026", "Diploma in Fraud Management & AML · Alison · 2025",
         "Risk Management · The Open University · 2024"]
