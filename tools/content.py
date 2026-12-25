"""The words on the cards, the buttons and the links. The artwork and the README are both built from these.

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
]

BUTTONS = [
    {"key": "ask", "label": "Ask Capy about my work", "link": ASK, "primary": True},
    {"key": "portfolio", "label": "See the portfolio", "link": SITE, "primary": False},
    {"key": "linkedin", "label": "LinkedIn", "link": LINKEDIN, "primary": False},
]
