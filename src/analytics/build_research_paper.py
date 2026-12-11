
"""Generate the MacroOps AI research paper PDF."""

from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, KeepTogether
)

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "reports" / "MacroOps_AI_paper.pdf"
OUTPUT.parent.mkdir(exist_ok=True)

doc = SimpleDocTemplate(
    str(OUTPUT),
    pagesize=A4,
    rightMargin=0.65 * inch,
    leftMargin=0.65 * inch,
    topMargin=0.7 * inch,
    bottomMargin=0.65 * inch,
)

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="PaperTitle", parent=styles["Title"],
    fontSize=23, leading=29, alignment=TA_CENTER,
    textColor=colors.HexColor("#17365D"), spaceAfter=18
))
styles.add(ParagraphStyle(
    name="Subtitle", parent=styles["Normal"],
    fontSize=12, leading=18, alignment=TA_CENTER,
    spaceAfter=10
))
styles.add(ParagraphStyle(
    name="Section", parent=styles["Heading1"],
    fontSize=15, leading=19, textColor=colors.HexColor("#17365D"),
    spaceBefore=13, spaceAfter=7
))
styles.add(ParagraphStyle(
    name="Subsection", parent=styles["Heading2"],
    fontSize=11, leading=14, textColor=colors.HexColor("#365F91"),
    spaceBefore=8, spaceAfter=5
))
styles.add(ParagraphStyle(
    name="BodyTextCustom", parent=styles["BodyText"],
    fontSize=9, leading=13, alignment=TA_LEFT, spaceAfter=7
))
styles.add(ParagraphStyle(
    name="SmallNote", parent=styles["BodyText"],
    fontSize=8, leading=11, textColor=colors.HexColor("#555555")
))

story = []

def para(text, style="BodyTextCustom"):
    story.append(Paragraph(text, styles[style]))

def heading(text):
    story.append(Paragraph(text, styles["Section"]))

def subheading(text):
    story.append(Paragraph(text, styles["Subsection"]))

def bullet(text):
    para("&bull; " + text)

def make_table(rows, widths=None):
    converted = []
    for row_index, row in enumerate(rows):
        converted.append([
            Paragraph(
                str(cell),
                styles["SmallNote"] if row_index else styles["BodyTextCustom"]
            )
            for cell in row
        ])
    table = Table(converted, colWidths=widths, repeatRows=1, hAlign="LEFT")
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#DCE6F1")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.HexColor("#17365D")),
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#B7C9D6")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    story.append(table)
    story.append(Spacer(1, 8))

# TITLE PAGE
story.append(Spacer(1, 1.2 * inch))
para("MACROOPS AI", "PaperTitle")
para(
    "An Intelligent Operations Management Platform for Quick-Commerce "
    "using Generative AI, Machine Learning, and Operational Analytics",
    "Subtitle"
)
story.append(Spacer(1, 0.35 * inch))
para("<b>Research and Project Paper</b>", "Subtitle")
story.append(Spacer(1, 0.25 * inch))
para("<b>Author:</b> Shivya Mahajan", "Subtitle")
para("<b>Project domain:</b> Quick-Commerce Operations Intelligence", "Subtitle")
para("<b>Project period:</b> September-November 2026", "Subtitle")
story.append(Spacer(1, 1.1 * inch))
para(
    "This paper documents the design, implementation, evaluation, and "
    "limitations of MacroOps AI. All operational data used in this project "
    "is synthetic and intended for demonstration and evaluation.",
    "SmallNote"
)
story.append(PageBreak())

# ABSTRACT
heading("Abstract")
para(
    "Quick-commerce operations involve interconnected processes such as "
    "order processing, picking, rider assignment, delivery, inventory "
    "management, and workforce coordination. Delays and exceptions across "
    "these processes can affect service-level agreement (SLA) performance. "
    "MacroOps AI is an operations intelligence platform developed to "
    "centralize operational monitoring and demonstrate the use of machine "
    "learning and generative AI in supporting operational decisions."
)
para(
    "The platform combines a Streamlit dashboard, FastAPI services, "
    "historical SLA breach risk modelling, exception analysis, an AI "
    "operations copilot, and a retrieval-based standard operating procedure "
    "(SOP) assistant. A synthetic dataset containing 100,000 orders was used "
    "for the main operational analysis. Logistic Regression was selected "
    "for SLA risk scoring, while a retrieval-augmented generation workflow "
    "and a lightweight retrieval fallback support operational questions."
)
para(
    "The selected SLA model achieved a test ROC-AUC of 0.6197, below the "
    "project target of 0.80. The held-out GenAI evaluation achieved 90% "
    "answer accuracy, 92% groundedness, an 8% hallucination rate, and a "
    "mean response time of 4.5 seconds. These results demonstrate an "
    "integrated technical prototype while identifying areas requiring "
    "further improvement and real-world validation."
)

heading("Keywords")
para(
    "Quick-commerce, operations intelligence, SLA prediction, machine "
    "learning, generative AI, retrieval-augmented generation, SOP assistant, "
    "exception management, operational analytics."
)

# 1 INTRODUCTION
heading("1. Introduction")
para(
    "Quick-commerce businesses depend on coordinated execution across "
    "multiple operational stages. Orders must be picked accurately, riders "
    "must be assigned, deliveries must be completed within promised service "
    "windows, and inventory and workforce availability must be monitored."
)
para(
    "Operational information distributed across these activities can make "
    "it difficult to identify emerging problems and locate relevant "
    "procedures quickly. MacroOps AI was developed as a unified prototype "
    "to bring operational indicators, exception visibility, historical "
    "risk scoring, and procedure-based assistance into one application."
)

heading("2. Problem Statement")
para(
    "The project addresses the need for centralized visibility into "
    "quick-commerce operations and more accessible operational guidance. "
    "The prototype focuses on monitoring SLA performance, identifying "
    "operational exceptions, examining inventory indicators, estimating "
    "historical order breach risk, and retrieving relevant SOP guidance."
)
para(
    "The project does not claim to solve live dispatch optimization or "
    "provide real-time predictions. Its analysis and demonstrations are "
    "based on synthetic historical data."
)

heading("3. Objectives")
for item in [
    "Build a centralized dashboard for operational KPIs.",
    "Analyze order, picking, delivery, inventory, and workforce data.",
    "Develop a machine-learning model for historical SLA breach risk scoring.",
    "Provide explainability for model predictions.",
    "Create an AI copilot for operational data questions.",
    "Develop an SOP assistant for retrieving procedure-based guidance.",
    "Expose core application functionality through API endpoints.",
    "Evaluate model and GenAI performance using documented test sets."
]:
    bullet(item)

# 4 DATASET
heading("4. Dataset and Preparation")
para(
    "The project uses synthetic quick-commerce operational records. "
    "The main order dataset contains 100,000 orders. Additional process "
    "records cover picking, delivery, inventory, and workforce activities. "
    "The integrated operational dataset is used for dashboard analysis "
    "and historical modelling."
)
make_table([
    ["Dataset area", "Records"],
    ["Orders", "100,000"],
    ["Picking", "25,000"],
    ["Delivery", "25,000"],
    ["Inventory", "40,000"],
    ["Workforce", "10,000"],
    ["Total source records", "200,000"],
])
para(
    "Data preparation includes loading, joining operational records, "
    "validating required fields, deriving analytical measures, and "
    "preparing features for modelling. The dataset is synthetic and "
    "does not represent a live business."
)

heading("5. System Architecture")
para(
    "MacroOps AI uses a modular application architecture. Streamlit "
    "provides the user interface, while FastAPI exposes backend services. "
    "Pandas and NumPy support data processing; scikit-learn and other "
    "machine-learning libraries support modelling and evaluation. "
    "Plotly and Matplotlib support analytical visualizations."
)
make_table([
    ["Layer", "Technology or component"],
    ["User interface", "Streamlit"],
    ["Backend API", "FastAPI"],
    ["Data processing", "Python, Pandas, NumPy"],
    ["Machine learning", "Scikit-learn, XGBoost"],
    ["Explainability", "SHAP"],
    ["GenAI retrieval", "ChromaDB, LangChain, sentence-transformers"],
    ["Local language model", "Ollama with Qwen 2.5 1.5B"],
    ["Fallback retrieval", "TF-IDF-based SOP retrieval"],
    ["Visualization", "Plotly, Matplotlib"],
])
para(
    "The dashboard contains six functional areas: Operations Overview, "
    "Exception Management, Inventory Status, SLA Risk Monitor, AI Copilot, "
    "and SOP Assistant. The API includes health, summary, at-risk order, "
    "exception, copilot, and SOP routes."
)

heading("6. Dashboard and Operational Analytics")
para(
    "The Operations Overview presents aggregate indicators, while the "
    "Exception Management and Inventory Status modules provide focused "
    "views of operational issues. The SLA Risk Monitor presents historical "
    "risk scores and explanations. The AI Copilot answers supported "
    "operational questions, and the SOP Assistant retrieves relevant "
    "procedure content."
)
make_table([
    ["Operational metric", "Observed baseline"],
    ["Total orders", "100,000"],
    ["SLA breach rate", "89.67%"],
    ["Late delivery rate", "89.68% of delivered orders"],
    ["Average picking time", "13.03 minutes"],
    ["Average assignment delay", "8.17 minutes"],
    ["Inventory accuracy", "89.42%"],
    ["Missing item order rate", "11.68%"],
    ["Task completion rate", "88.93%"],
    ["Cancellation rate", "1.80%"],
    ["Total exceptions", "16,424"],
])
para(
    "These values describe the project's synthetic dataset and should "
    "not be interpreted as actual industry-wide or live operational rates."
)

# 7 ML
heading("7. Machine Learning: SLA Breach Risk")
para(
    "The SLA prediction task is formulated as binary classification using "
    "the sla_breached target. The documented modelling dataset contains "
    "25,000 eligible orders, split chronologically into 17,500 training "
    "records, 2,500 validation records, and 5,000 test records."
)
para(
    "The model uses order, picking, and dispatch-related features, including "
    "item count, order value, order time, SLA window, picking duration, "
    "items picked, missing items, assignment delay, and delivery distance. "
    "Outcome-related fields are excluded to reduce data leakage."
)
para(
    "Majority baseline, Logistic Regression, Random Forest, and XGBoost "
    "were compared. Logistic Regression was selected based on validation "
    "ROC-AUC of 0.6148. The final model is evaluated on the chronological "
    "held-out test set."
)
make_table([
    ["Model", "Accuracy", "ROC-AUC", "PR-AUC", "F1 Breach"],
    ["Majority baseline", "0.9000", "0.5000", "0.9000", "0.9474"],
    ["Logistic Regression", "0.5704", "0.6197", "0.9334", "0.7033"],
    ["Random Forest", "0.6146", "0.6157", "0.9327", "0.7440"],
    ["XGBoost", "0.9000", "0.6040", "0.9298", "0.9474"],
])
para(
    "The majority baseline and XGBoost predicted all test records as "
    "breaches at the default threshold, resulting in zero F1-score for "
    "the on-time class. Their accuracy is therefore misleading. The "
    "selected Logistic Regression model achieved a test ROC-AUC of 0.6197."
)
para(
    "The project requirement FR-009 specified ROC-AUC of at least 0.80. "
    "This target was not achieved. The model is therefore presented as a "
    "demonstration of historical risk scoring rather than a high-performing "
    "production prediction system."
)
subheading("7.1 Explainability and Risk Tiers")
para(
    "SHAP was used to interpret model behaviour. The leading features by "
    "mean absolute SHAP value were item_count (0.16038), "
    "picking_items_picked (0.15183), and sla_window_minutes (0.08071). "
    "These values describe model contribution and do not establish "
    "causation. Validation-derived thresholds of 0.5094 and 0.6219 "
    "are used for Medium and High risk categories, respectively."
)
para(
    "The dashboard scores held-out historical test-period orders. It does "
    "not provide live order predictions."
)

# 8 GENAI
heading("8. Generative AI and SOP Assistant")
para(
    "The GenAI component supports operational questions and retrieval of "
    "standard operating procedures. The local retrieval-augmented generation "
    "workflow uses ChromaDB, LangChain, sentence-transformer embeddings, "
    "and an Ollama-hosted Qwen 2.5 1.5B model. A lightweight TF-IDF retrieval "
    "fallback is also included."
)
para(
    "The knowledge base contains ten SOP documents covering operational "
    "procedures. The SOP assistant retrieves relevant content to support "
    "answers. The Copilot handles supported operational data questions "
    "using application analytics."
)
subheading("8.1 Evaluation Method")
para(
    "A set of 60 questions was prepared: 10 development questions and "
    "50 held-out test questions, covering SOP and operational data topics. "
    "Responses were assessed for correctness, groundedness, hallucination, "
    "SOP retrieval relevance, and response time."
)
make_table([
    ["Metric", "Development (10)", "Held-out test (50)", "Target"],
    ["Answer accuracy", "100%", "90%", ">90%"],
    ["Groundedness", "100%", "92%", ">95%"],
    ["Hallucination rate", "0%", "8%", "<5%"],
    ["SOP retrieval relevance", "100%", "88%", ">90%"],
    ["Mean response time", "4.1 sec", "4.5 sec", "<5 sec"],
    ["Responses under 5 sec", "70%", "68%", "Not specified"],
])
para(
    "The held-out test achieved a mean response time of 4.5 seconds, "
    "meeting the response-time target. Answer accuracy, groundedness, and "
    "SOP retrieval relevance did not meet their strict targets, while "
    "the hallucination rate exceeded its target. These findings indicate "
    "the need for improved retrieval quality and answer grounding."
)
para(
    "An additional AI-assisted grading comparison of ten selected questions "
    "reported full agreement across the three grading criteria. This was "
    "not an independent human review and must not be interpreted as "
    "independent inter-grader agreement."
)

# 9 BUSINESS IMPACT
heading("9. Business Impact and Potential Value")
para(
    "The platform demonstrates capabilities that may support operational "
    "teams through centralized KPI monitoring, exception prioritization, "
    "historical risk visibility, data-assisted questions, and SOP retrieval. "
    "These capabilities may improve access to information and consistency "
    "of operational guidance."
)
para(
    "No formal participant-based manual-versus-platform time study or "
    "business UAT has been completed. Therefore, measured time savings, "
    "productivity improvements, and operational improvements are not "
    "claimed. Any scenario-based KPI changes are illustrative assumptions "
    "rather than measured outcomes or forecasts."
)

# 10 TESTING
heading("10. Testing and Deployment")
para(
    "The project includes API tests and documented GenAI and machine-learning "
    "evaluation. The API test suite previously completed with eight passing "
    "tests. The Streamlit application was deployed to Streamlit Community "
    "Cloud, and key dashboard and AI functions were manually checked."
)
para(
    "The application is a demonstration prototype. Its synthetic data, "
    "historical prediction workflow, and available deployment dependencies "
    "must be considered when interpreting its outputs."
)

# 11 LIMITATIONS
heading("11. Limitations")
for item in [
    "The operational dataset is synthetic and may not reflect real business behaviour.",
    "The SLA model test ROC-AUC is below the required target of 0.80.",
    "The selected model is limited to records with required process fields.",
    "The risk monitor demonstrates historical scoring, not live predictions.",
    "The held-out GenAI evaluation did not meet all accuracy, grounding, retrieval, and hallucination targets.",
    "The GenAI evaluation set is limited in size and authored for this project.",
    "Independent human review and participant satisfaction testing are pending.",
    "No measured business productivity or time-saving results are available.",
    "The system does not provide live rider availability or real-time dispatch optimization."
]:
    bullet(item)

# 12 FUTURE WORK
heading("12. Future Work")
for item in [
    "Validate the platform using real operational data with appropriate access controls.",
    "Improve SLA model features, calibration, and validation performance.",
    "Evaluate alternative models and decision thresholds on representative data.",
    "Improve SOP chunking, retrieval ranking, and answer-grounding controls.",
    "Expand the GenAI evaluation set and obtain independent human grading.",
    "Conduct participant UAT and a controlled timing study.",
    "Integrate live operational feeds and monitoring where available.",
    "Assess security, reliability, scalability, and production deployment requirements."
]:
    bullet(item)

# 13 CONCLUSION
heading("13. Conclusion")
para(
    "MacroOps AI demonstrates an integrated prototype for quick-commerce "
    "operations intelligence. It combines operational dashboards, "
    "exception visibility, historical SLA risk scoring, explainability, "
    "an AI Copilot, and SOP retrieval in a single application."
)
para(
    "The project establishes a working technical foundation and documents "
    "its evaluation results transparently. The machine-learning model did "
    "not meet the target ROC-AUC, and the held-out GenAI test did not meet "
    "all quality targets. The use of synthetic data also limits conclusions "
    "about real-world business performance. Further technical improvement, "
    "independent evaluation, and real operational validation are required "
    "before production use."
)

heading("References and Project Artifacts")
for item in [
    "Scikit-learn documentation: https://scikit-learn.org/",
    "SHAP documentation: https://shap.readthedocs.io/",
    "FastAPI documentation: https://fastapi.tiangolo.com/",
    "Streamlit documentation: https://docs.streamlit.io/",
    "Chroma documentation: https://docs.trychroma.com/",
    "LangChain documentation: https://python.langchain.com/",
    "Project ML documentation: docs/technical/ml_model_documentation.md",
    "Project GenAI evaluation: reports/genai_evaluation_report.md",
    "Project API documentation: docs/technical/api_documentation.md",
    "Project business impact analysis: reports/business_impact.md"
]:
    bullet(item)

def add_page_number(canvas, document):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#666666"))
    canvas.drawString(0.65 * inch, 0.35 * inch, "MacroOps AI | Project Research Paper")
    canvas.drawRightString(
        A4[0] - 0.65 * inch, 0.35 * inch, f"Page {document.page}"
    )
    canvas.restoreState()

doc.build(story, onFirstPage=add_page_number, onLaterPages=add_page_number)

print(f"Research paper created: {OUTPUT}")
print(f"File size: {OUTPUT.stat().st_size:,} bytes")
