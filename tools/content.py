"""The words on the cards, the lists, the buttons and the links. The artwork and the README are built from these.

Every figure here is the one published on the portfolio (wenjun78.github.io/portfolio), with the condition it
was measured under. Change a number there first, then here, then run `python tools/build.py`.
"""

SITE = "https://wenjun78.github.io/portfolio/"
ASK = SITE + "ask/"
LINKEDIN = "https://www.linkedin.com/in/wjun/"
ART = "assets/"  # relative, so the page keeps working whatever the repository is called

NAME = "Lau Wen Jun"
LINE = "Building useful intelligence."

WORK = [
    {
        "key": "bicopilot",
        "name": "BI Copilot",
        "question": "How much did each category sell last quarter?",
        "figure": "43 of 45",
        "result": "held-out queries matched the reference results. The rule compiler alone matched 22.",
        "stack": "LangGraph, FastAPI and React, BM25 with pgvector",
        "link": SITE + "bicopilot.html",
        "glyph": "bars",
    },
    {
        "key": "driveguard",
        "name": "DriveGuard",
        "question": "Which drives need attention before they fail?",
        "figure": "85 of 120",
        "result": "failing drives flagged up to 30 days ahead. A SMART threshold rule flagged 6.",
        "stack": "Databricks, MLflow, XGBoost, TreeSHAP",
        "link": SITE + "driveguard.html",
        "glyph": "drive",
    },
    {
        "key": "askcapy",
        "name": "Ask Capy",
        "question": "What kind of AI work does WenJun do?",
        "figure": "220 of 220",
        "result": "regression questions ranked the expected note in the top six, 215 of them in the top three.",
        "stack": "FastAPI, LangGraph, BM25 with reciprocal rank fusion",
        "link": ASK,
        "glyph": "capy",
    },
    {
        "key": "moloa",
        "name": "MOLOA",
        "question": "Which mortgages should a reviewer see first?",
        "figure": "37%",
        "result": "of defaults over the next 18 months fell in the highest-risk 5% at month six.",
        "stack": "PyTorch, XGBoost, survival analysis",
        "link": SITE + "moloa.html",
        "glyph": "rank",
    },
    {
        "key": "refvision",
        "name": "RefVision",
        "question": "Which signal did the referee just give?",
        "figure": "On-device",
        "result": "recognition of football referee signals in the browser. Each decision is logged locally, with no cloud model.",
        "stack": "MediaPipe, JavaScript, computer vision",
        "link": "https://wenjun78.github.io/FIFA/RefVision/docs/refvision.html",
        "glyph": "cards",
    },
    {
        "key": "signlanguage",
        "name": "Malaysian Sign Language",
        "question": "Which of 30 signs is this hand making?",
        "figure": "97.65%",
        "result": "test accuracy on 30 gestures, from 2,975 landmark sequences and a bidirectional LSTM.",
        "stack": "PyTorch, MediaPipe, BiLSTM",
        "link": "https://huggingface.co/spaces/wenjun78/gesture",
        "glyph": "hand",
    },
]

# More projects, as a plain list: name, where to try it or read about it, and the result with what it was measured on.
MORE = [
    ("Medical Visual Question Answering", "https://huggingface.co/spaces/wenjun78/medvqa",
     "BiomedCLIP reached 83.88% exact-match accuracy on 1,061 SLAKE test questions, against 80.87% for a ResNet50–Transformer baseline."),
    ("Pneumonia Detection with XAI", "https://huggingface.co/spaces/wenjun78/pneumonia_detection",
     "VGG16 reached 95.42% F1 on the pneumonia class across 624 test X-rays. Grad-CAM++ and LIME show which regions drove each prediction."),
    ("Blood Cell Classification", "https://huggingface.co/spaces/wenjun78/blood_cell",
     "VGG16 reached 96.65% macro F1 on 2,140 test images of eight cell types."),
    ("Bone Fracture Detection", "https://huggingface.co/spaces/wenjun78/bonefracture",
     "YOLO12n reached 94.1% mAP@50 across ten categories. The test set is small, at 64 images."),
    ("NASA Engine Remaining Useful Life", SITE + "XAI/xai_dashboard.html",
     "An explanation dashboard for 100 test engines from C-MAPSS FD001, with what-if analysis, sensor degradation and feature importance."),
    ("Anomaly Detection in Transactions", SITE + "project/anomaly/Anomaly%20Detection.html",
     "15 methods compared on 366 days of synthetic sales. The LSTM autoencoder scored 0.98 F1 across the full series, training days included."),
    ("ACS Triage and Reinforcement Learning", "https://github.com/wenjun78/portfolio/blob/main/healthcare/cardiac-triage/README.md",
     "A random forest reached 84.6% accuracy on 17,692 visits from 9,213 patients, cross-validated in five folds grouped by patient. Retrospective research."),
    ("Penalty Save Simulation", "https://wenjun78.github.io/FIFA/PenaltySaver/vr_penalty_saver.html",
     "A first-person goalkeeper simulation for VR and the browser, with physics-based ball flight."),
]

EXPERIENCE = [
    ("AI System Engineer, Lenovo", "April 2025 to present", [
        "Led development of the Customer Master Data Assistant, live since October 2026. It searches 720+ fields across 60+ tables and writes read-only SQL over 13M+ customer records.",
        "Cut sequential LLM calls from 6–7 to 2 per query, a 67–71% reduction, with rule-based routing.",
        "Built an MCP-enabled RAG assistant in Langflow that makes Jira and Confluence updates searchable within 30 seconds while respecting access permissions.",
        "Led Malaysia's delivery of the North America and Fujitsu data migrations, both finished one sprint early. Replacing Pentaho transfers with Bash and bulk SQL took the main table's copy from 4–6 hours to under a minute.",
        "Maintain 60+ production pipelines that synchronise data in under a minute, on Kafka, Flink, PostgreSQL and Apache Doris.",
    ]),
    ("Independent AI/ML Researcher, with Universiti Brunei Darussalam", "February 2024 to April 2025", [
        "Led the machine learning analysis for a study of 3,639 undergraduates, published in Asia Pacific Education Review.",
        "Built MOLOA for mortgage risk assessment and a medical visual question answering system. Healthcare research covered cardiac triage and medical imaging.",
    ]),
    ("Data Scientist, Tycheverse", "April to November 2024", [
        "Isolation Forest reached 94.5% alert accuracy on manually labelled transactions, a 35% relative gain over the Z-score baseline. Deployed an Isolation Forest–LSTM ensemble with Docker and FastAPI.",
        "Targeted campaigns lifted conversion by 7 percentage points in A/B tests. AWS pipelines processed 1M+ records weekly, and eight Tableau dashboards served 50+ stakeholders.",
    ]),
    ("Data Analyst, Ministry of Education, Brunei Darussalam", "August 2022 to February 2024", [
        "Co-led national studies on enrolment, graduate employment and employer satisfaction. The reports informed four policy recommendations.",
        "Enrolment forecasts stayed under 5% mean absolute percentage error. Three Power BI dashboards served 100+ stakeholders, and automation with Power Automate saved 10 hours a week.",
    ]),
]

TOOLS = [
    ("LLM systems", "LangChain, LangGraph, Langflow, MCP, retrieval with pgvector, natural-language-to-SQL, vLLM, LoRA and QLoRA"),
    ("Data", "Kafka, Flink, PostgreSQL, Apache Doris, Databricks, AWS"),
    ("Machine learning", "XGBoost, PyTorch, TensorFlow, scikit-learn, MLflow, SHAP"),
    ("Vision and sequences", "MediaPipe, YOLO, BiomedCLIP, VGG16, LSTM"),
    ("Shipping", "FastAPI, Docker, Kubernetes"),
    ("Analytics", "Power BI, Tableau, Power Automate, A/B testing"),
    ("Languages", "Python, SQL, Java, Rust, Bash, R, PowerShell, SAS"),
]

CERTIFICATES = [
    "AWS Certified Machine Learning – Specialty",
    "Databricks Certified Data Engineer Associate",
    "Microsoft Azure AI Engineer Associate",
    "Microsoft Azure Data Scientist Associate",
    "Microsoft Power BI Data Analyst Associate",
]
ALSO_CERTIFIED = "Azure Database Administrator Associate, NVIDIA Generative AI with Diffusion Models, DeepLearning.AI Machine Learning in Production, Tableau Desktop Specialist and SAS Certified Professional Advanced Programming"

DEGREES = [
    "MS in Computer Science (Artificial Intelligence), Georgia Tech. Part-time, in progress.",
    "Master of Applied Statistics, University of Malaya. Distinction, 2021.",
]

BUTTONS = [
    {"key": "ask", "label": "Ask Capy about my work", "link": ASK, "primary": True},
    {"key": "portfolio", "label": "See the portfolio", "link": SITE, "primary": False},
    {"key": "linkedin", "label": "LinkedIn", "link": LINKEDIN, "primary": False},
]
