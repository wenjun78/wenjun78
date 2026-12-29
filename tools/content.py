"""The words on the cards, the lists, the buttons and the links. The artwork and the README are built from these.

Every figure here is the one published on the portfolio (wenjun78.github.io/portfolio), with the condition it
was measured under. Change a number there first, then here, then run `python tools/build.py`.
"""

SITE = "https://wenjun78.github.io/portfolio/"
ASK = SITE + "ask/"
LINKEDIN = "https://www.linkedin.com/in/wjun/"
ART = "assets/"  # relative, so the page keeps working whatever the repository is called

NAME = "Wen Jun Lau"
SHORT_NAME = "Wen Jun"
LINE = "AI System Engineer"

WORK = [
    {
        "key": "bicopilot",
        "name": "BI Copilot",
        "question": "Which category sold the most last quarter?",
        "figure": "43 of 45",
        "result": "held-out queries matched the reference rows, compared with 22 for the compiler alone.",
        "stack": "LangGraph, FastAPI and React, BM25 with pgvector",
        "link": SITE + "bicopilot/",
        "action": "Try a sales query",
        "comparison": (45, "Matching results on 45 held-out queries", (("BI Copilot", 43), ("Compiler only", 22))),
        "glyph": "bars",
    },
    {
        "key": "driveguard",
        "name": "DriveGuard",
        "question": "Which drives need attention before they fail?",
        "figure": "18 days",
        "result": "of median warning for detected failures, versus 8 days with a SMART rule. Both methods could flag 0.5% of drives daily.",
        "stack": "Databricks, MLflow, XGBoost, TreeSHAP",
        "link": SITE + "driveguard/",
        "action": "Open the fleet console",
        "glyph": "drive",
    },
    {
        "key": "askcapy",
        "name": "Ask WJ",
        "question": "What did Wen Jun build at Lenovo?",
        "figure": "220 of 220",
        "result": "English questions retrieved the expected note in the top three offline. A separate Chinese test passed 10/10.",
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
        "link": "https://wenjun78.github.io/MOLOA/demo/moloa_demo.html",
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
    ("ACS Triage and Reinforcement Learning", SITE + "#research",
     "A safety-weighted Double DQN reached 96.0% sensitivity for major adverse cardiac events labelled from clinical notes in retrospective five-fold validation of 17,692 visits grouped by 9,213 patients."),
    ("Penalty Save Simulation", "https://wenjun78.github.io/FIFA/PenaltySaver/vr_penalty_saver.html",
     "A first-person goalkeeper simulation for VR and the browser, with physics-based ball flight."),
]

EXPERIENCE = [
    ("Lenovo · AI Data Engineer to AI System Engineer", "April 2025 to present", [
        "Moved into AI systems engineering in **10 months** and led the October 2026 launch of the Customer Master Data Assistant.",
        "Matched questions to 720+ fields across 60+ tables with pgvector and enforced read-only SQL, approved joins, regional access and field masking.",
        "Built an MCP-enabled RAG assistant in Langflow that makes Jira and Confluence updates searchable within 30 seconds while respecting access permissions.",
        "Led Malaysia’s **four-person team** on the North America and Fujitsu migrations and delivered both one sprint early.",
        "Replaced Pentaho transfers with Bash and bulk SQL, cutting the main table’s copy time from 4–6 hours to under a minute while migrating and reconciling 60+ tables in about two hours with zero row-count mismatches.",
        "Maintained 60+ production Kafka and Flink pipelines with sub-minute synchronisation and compared PostgreSQL records against Apache Doris history to trace data discrepancies.",
    ]),
    ("Independent AI/ML research", "February 2024 to April 2025", [
        "Compared 20 model configurations in a study of 3,639 undergraduates, achieving 73.1% F1 and 94.6% ROC-AUC with oversampled XGBoost.",
        "Built a three-phase multi-agent mortgage risk model and a medical visual question answering system, and evaluated cardiac triage models retrospectively.",
    ]),
    ("Tycheverse · Data Scientist", "April to November 2024", [
        "Isolation Forest classified **94.5% of all manually labelled transactions** correctly, compared with 70% for Z-scores.",
        "Deployed an Isolation Forest–LSTM ensemble with Docker and FastAPI.",
        "Targeting campaigns by purchase history raised conversion by **7 percentage points** in A/B tests.",
        "Built AWS pipelines for 1M+ records a week and eight Tableau dashboards for 50+ stakeholders.",
    ]),
    ("Ministry of Education, Brunei Darussalam · Power BI Developer to Data Analyst", "August 2022 to February 2024", [
        "Became a Data Analyst in four months, supervised two staff and co-led three national studies on enrolment, graduate employment and employer satisfaction.",
        "Authored reports that informed **four policy recommendations** on budgets, investment, resource use and enrolment.",
        "Forecast enrolment with less than 5% mean absolute percentage error.",
        "Built three Power BI dashboards for 100+ stakeholders and saved 10 hours a week by automating data processing.",
    ]),
]

TOOLS = [
    ("LLM systems", "LangChain, LangGraph, Langflow, MCP, retrieval with pgvector, natural-language-to-SQL, vLLM, LoRA and QLoRA"),
    ("Data", "Kafka, Flink, PostgreSQL, Apache Doris, Databricks, AWS"),
    ("Machine learning", "XGBoost, PyTorch, TensorFlow, scikit-learn, MLflow, SHAP"),
    ("Vision and sequences", "MediaPipe, YOLO, BiomedCLIP, VGG16, LSTM"),
    ("Deployment", "FastAPI, Docker, Kubernetes"),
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

BUTTONS = [
    {"key": "ask", "label": "Ask WJ", "link": ASK, "primary": True},
    {"key": "portfolio", "label": "Portfolio", "link": SITE, "primary": False},
    {"key": "linkedin", "label": "LinkedIn", "link": LINKEDIN, "primary": False},
]
