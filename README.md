<!-- Built by tools/build.py. To change it, edit tools/content.py (cards, lists, links) or the page text in tools/build.py, then run the build. -->

<a href="https://wenjun78.github.io/portfolio/ask/"><img src="assets/river.svg" width="100%" alt="Lau Wen Jun. Building useful intelligence. A capybara rests chin-deep in a river at night under a leaning tree. Fireflies in the tree blink out of step, then fall into rhythm and flash together."></a>

I'm WenJun, an AI System Engineer at Lenovo in Malaysia. I led the development of the Customer Master Data Assistant, which lets teams query 720+ fields across 60+ tables in plain English and covers 13M+ customer records. I also maintain 60+ production data pipelines on Kafka, Flink, PostgreSQL and Apache Doris.

Outside work I build my own projects and measure them. The ones below come with something to try, and every figure is stated with what it was measured on. If you would rather not read, ask Capy, the capybara in the banner: it answers questions about my work from my own notes.

<p>
  <a href="https://wenjun78.github.io/portfolio/ask/"><img src="assets/button-ask.svg" height="44" alt="Ask Capy about my work"></a>
  <a href="https://wenjun78.github.io/portfolio/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/button-portfolio-dark.svg"><img src="assets/button-portfolio-light.svg" height="44" alt="See the portfolio"></picture></a>
  <a href="https://www.linkedin.com/in/wjun/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/button-linkedin-dark.svg"><img src="assets/button-linkedin-light.svg" height="44" alt="LinkedIn"></picture></a>
</p>

## Selected work

<p>
  <a href="https://wenjun78.github.io/portfolio/bicopilot.html"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/work-bicopilot-dark.svg"><img src="assets/work-bicopilot-light.svg" width="404" alt="BI Copilot. How much did each category sell last quarter? 43 of 45 held-out queries matched the reference results. The rule compiler alone matched 22. Built with LangGraph, FastAPI and React, BM25 with pgvector."></picture></a>
  <a href="https://wenjun78.github.io/portfolio/driveguard.html"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/work-driveguard-dark.svg"><img src="assets/work-driveguard-light.svg" width="404" alt="DriveGuard. Which drives need attention before they fail? 85 of 120 failing drives flagged up to 30 days ahead. A SMART threshold rule flagged 6. Built with Databricks, MLflow, XGBoost, TreeSHAP."></picture></a>
  <a href="https://wenjun78.github.io/portfolio/ask/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/work-askcapy-dark.svg"><img src="assets/work-askcapy-light.svg" width="404" alt="Ask Capy. What kind of AI work does WenJun do? 220 of 220 regression questions ranked the expected note in the top six, 215 of them in the top three. Built with FastAPI, LangGraph, BM25 with reciprocal rank fusion."></picture></a>
  <a href="https://wenjun78.github.io/portfolio/moloa.html"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/work-moloa-dark.svg"><img src="assets/work-moloa-light.svg" width="404" alt="MOLOA. Which mortgages should a reviewer see first? 37% of defaults over the next 18 months fell in the highest-risk 5% at month six. Built with PyTorch, XGBoost, survival analysis."></picture></a>
  <a href="https://wenjun78.github.io/FIFA/RefVision/docs/refvision.html"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/work-refvision-dark.svg"><img src="assets/work-refvision-light.svg" width="404" alt="RefVision. Which signal did the referee just give? On-device recognition of football referee signals in the browser. Each decision is logged locally, with no cloud model. Built with MediaPipe, JavaScript, computer vision."></picture></a>
  <a href="https://huggingface.co/spaces/wenjun78/gesture"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/work-signlanguage-dark.svg"><img src="assets/work-signlanguage-light.svg" width="404" alt="Malaysian Sign Language. Which of 30 signs is this hand making? 97.65% test accuracy on 30 gestures, from 2,975 landmark sequences and a bidirectional LSTM. Built with PyTorch, MediaPipe, BiLSTM."></picture></a>
</p>

### More projects

- **[Medical Visual Question Answering](https://huggingface.co/spaces/wenjun78/medvqa).** BiomedCLIP reached 83.88% exact-match accuracy on 1,061 SLAKE test questions, against 80.87% for a ResNet50–Transformer baseline.
- **[Pneumonia Detection with XAI](https://huggingface.co/spaces/wenjun78/pneumonia_detection).** VGG16 reached 95.42% F1 on the pneumonia class across 624 test X-rays. Grad-CAM++ and LIME show which regions drove each prediction.
- **[Blood Cell Classification](https://huggingface.co/spaces/wenjun78/blood_cell).** VGG16 reached 96.65% macro F1 on 2,140 test images of eight cell types.
- **[Bone Fracture Detection](https://huggingface.co/spaces/wenjun78/bonefracture).** YOLO12n reached 94.1% mAP@50 across ten categories. The test set is small, at 64 images.
- **[NASA Engine Remaining Useful Life](https://wenjun78.github.io/portfolio/XAI/xai_dashboard.html).** An explanation dashboard for 100 test engines from C-MAPSS FD001, with what-if analysis, sensor degradation and feature importance.
- **[Anomaly Detection in Transactions](https://wenjun78.github.io/portfolio/project/anomaly/Anomaly%20Detection.html).** 15 methods compared on 366 days of synthetic sales. The LSTM autoencoder scored 0.98 F1 across the full series, training days included.
- **[ACS Triage and Reinforcement Learning](https://github.com/wenjun78/portfolio/blob/main/healthcare/cardiac-triage/README.md).** A random forest reached 84.6% accuracy on 17,692 visits from 9,213 patients, cross-validated in five folds grouped by patient. Retrospective research.
- **[Penalty Save Simulation](https://wenjun78.github.io/FIFA/PenaltySaver/vr_penalty_saver.html).** A first-person goalkeeper simulation for VR and the browser, with physics-based ball flight.

The [portfolio](https://wenjun78.github.io/portfolio/) has all 22 projects, including product analytics, forecasting and A/B tests, and four [dashboard case studies](https://wenjun78.github.io/portfolio/dashboards.html) from earlier roles.

## Experience

### AI System Engineer, Lenovo

*April 2025 to present*

- Led development of the Customer Master Data Assistant, live since October 2026. It searches 720+ fields across 60+ tables and writes read-only SQL over 13M+ customer records.
- Cut sequential LLM calls from 6–7 to 2 per query, a 67–71% reduction, with rule-based routing.
- Built an MCP-enabled RAG assistant in Langflow that makes Jira and Confluence updates searchable within 30 seconds while respecting access permissions.
- Led Malaysia's delivery of the North America and Fujitsu data migrations, both finished one sprint early. Replacing Pentaho transfers with Bash and bulk SQL took the main table's copy from 4–6 hours to under a minute.
- Maintain 60+ production pipelines that synchronise data in under a minute, on Kafka, Flink, PostgreSQL and Apache Doris.

### Independent AI/ML Researcher, with Universiti Brunei Darussalam

*February 2024 to April 2025*

- Led the machine learning analysis for a study of 3,639 undergraduates, published in Asia Pacific Education Review.
- Built MOLOA for mortgage risk assessment and a medical visual question answering system. Healthcare research covered cardiac triage and medical imaging.

### Data Scientist, Tycheverse

*April to November 2024*

- Isolation Forest reached 94.5% alert accuracy on manually labelled transactions, a 35% relative gain over the Z-score baseline. Deployed an Isolation Forest–LSTM ensemble with Docker and FastAPI.
- Targeted campaigns lifted conversion by 7 percentage points in A/B tests. AWS pipelines processed 1M+ records weekly, and eight Tableau dashboards served 50+ stakeholders.

### Data Analyst, Ministry of Education, Brunei Darussalam

*August 2022 to February 2024*

- Co-led national studies on enrolment, graduate employment and employer satisfaction. The reports informed four policy recommendations.
- Enrolment forecasts stayed under 5% mean absolute percentage error. Three Power BI dashboards served 100+ stakeholders, and automation with Power Automate saved 10 hours a week.

## Research

**Predicting academic performance through machine learning: integrating demographic, psychological, and behavioral predictors using explainable AI.** Wen Jun Lau and Hanif Abdul Rahman. *Asia Pacific Education Review*, 2026. [doi.org/10.1007/s12564-026-10124-y](https://doi.org/10.1007/s12564-026-10124-y)

I led the machine learning analysis of 3,639 undergraduate records. XGBoost with oversampling reached 73.1% F1 and 94.6% ROC-AUC, and SHAP showed which predictors carried the most weight.

## Tools

<table>
  <tr><td><b>LLM systems</b></td><td>LangChain, LangGraph, Langflow, MCP, retrieval with pgvector, natural-language-to-SQL, vLLM, LoRA and QLoRA</td></tr>
  <tr><td><b>Data</b></td><td>Kafka, Flink, PostgreSQL, Apache Doris, Databricks, AWS</td></tr>
  <tr><td><b>Machine learning</b></td><td>XGBoost, PyTorch, TensorFlow, scikit-learn, MLflow, SHAP</td></tr>
  <tr><td><b>Vision and sequences</b></td><td>MediaPipe, YOLO, BiomedCLIP, VGG16, LSTM</td></tr>
  <tr><td><b>Shipping</b></td><td>FastAPI, Docker, Kubernetes</td></tr>
  <tr><td><b>Analytics</b></td><td>Power BI, Tableau, Power Automate, A/B testing</td></tr>
  <tr><td><b>Languages</b></td><td>Python, SQL, Java, Rust, Bash, R, PowerShell, SAS</td></tr>
</table>

### Certifications

- AWS Certified Machine Learning – Specialty
- Databricks Certified Data Engineer Associate
- Microsoft Azure AI Engineer Associate
- Microsoft Azure Data Scientist Associate
- Microsoft Power BI Data Analyst Associate

Also Azure Database Administrator Associate, NVIDIA Generative AI with Diffusion Models, DeepLearning.AI Machine Learning in Production, Tableau Desktop Specialist and SAS Certified Professional Advanced Programming.

### Education

- MS in Computer Science (Artificial Intelligence), Georgia Tech. Part-time, in progress.
- Master of Applied Statistics, University of Malaya. Distinction, 2021.

## Get in touch

I'm open to conversations about AI engineering, machine learning and applied research. [LinkedIn](https://www.linkedin.com/in/wjun/) is the best place to reach me.

<a href="https://wenjun78.github.io/portfolio/ask/"><img src="assets/ask-capy.svg" width="100%" alt="Still curious? Ask Capy. It answers from my own notes. The same river at night, with the capybara resting chin-deep and a few fireflies around it."></a>

<sub>The banner and the strip above are drawn in code for this page. The fireflies start out of step and fall into rhythm, the way they do along Malaysia's rivers.</sub>
