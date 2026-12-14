# MacroOps AI
### Intelligent Operations Management Platform for Quick-Commerce

**MacroEdtech GenAI Research Internship — Phase 03**  
**Project Duration:** September–November 2026  
**Author:** Shivya Mahajan  
**Mentor:** Sagar Sakalley, Founder & Director, MacroEdtech

## Project Overview

MacroOps AI is an operations intelligence platform designed to support quick-commerce operations through centralized analytics, historical SLA breach risk scoring, exception management, and AI-powered operational assistance.

The platform combines a Streamlit dashboard, FastAPI backend, machine learning, and Generative AI to demonstrate how operational data can be used to identify issues and retrieve relevant guidance.

**Important:** This project uses synthetic operational data. It is a demonstration platform, not a live production system.

## Live Demo

[Open MacroOps AI Dashboard](https://shivyamahajan-macroops-ai-srcappapp-zkoieo.streamlit.app/)

## Key Features

1. **Operations Overview** — Centralized operational KPIs and performance indicators.
2. **Exception Management** — Identification and prioritization of operational exceptions.
3. **Inventory Status** — Inventory accuracy and stock-related monitoring.
4. **SLA Risk Monitor** — Historical order breach risk scoring with model explanations.
5. **AI Copilot** — Answers supported operational data questions.
6. **SOP Assistant** — Retrieves relevant standard operating procedures.

## Technology Stack

| Area | Technologies |
|---|---|
| Programming | Python |
| Dashboard | Streamlit |
| Backend | FastAPI |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn, XGBoost |
| Explainability | SHAP |
| Generative AI | Ollama, Qwen 2.5 1.5B |
| RAG and Retrieval | LangChain, ChromaDB |
| Embeddings | all-MiniLM-L6-v2 |
| Visualization | Plotly, Matplotlib |
| Testing | Pytest |

## Dataset

The project uses synthetic quick-commerce operational records.

- 100,000 order records.
- 25,000 eligible records for SLA modelling.
- Additional picking, delivery, inventory, and workforce records.
- Integrated operational analysis across multiple process areas.

## Machine Learning Results

The SLA breach prediction task was evaluated using a chronological train-validation-test split.

**Selected model:** Logistic Regression

| Metric | Test Result |
|---|---:|
| Accuracy | 57.04% |
| ROC-AUC | 0.6197 |
| PR-AUC | 0.9334 |
| Breach F1-score | 0.7033 |
| Precision | 0.9292 |
| Recall | 0.5658 |

The project target was ROC-AUC of at least 0.80. This target was not achieved. The model is presented as a historical demonstration, not a production-ready prediction system.

SHAP is used to explain model behaviour.

## Generative AI Evaluation

The GenAI system was evaluated using 50 held-out test questions.

| Metric | Test Result |
|---|---:|
| Answer Accuracy | 90% |
| Groundedness | 92% |
| Hallucination Rate | 8% |
| SOP Retrieval Relevance | 88% |
| Average Response Time | 4.5 seconds |

The response-time target was met. Other quality metrics require further improvement.

## Backend API

Core API functionality includes:

- `/health`
- `/api/v1/summary`
- `/at-risk-orders`
- `/exceptions`
- `/copilot`
- `/sop`

Refer to `docs/technical/api_documentation.md` for details.

## Testing and Evaluation

- API test suite: 8 tests passed in the documented run.
- Machine-learning evaluation: completed on a held-out test set.
- GenAI evaluation: 10 development questions and 50 held-out test questions.
- Cloud deployment: key dashboard and AI functions manually verified.

## Business Impact

The project includes operational baseline analysis and illustrative improvement scenarios.

No measured productivity gains or time savings are claimed. Informal user acceptance testing was completed with two participants on 8 December 2026. No formal business sign-off or timing study was conducted.

See `reports/business_impact.md`.

## Repository Structure

```text
macroops-ai/
├── data/
│   ├── dummy/
│   ├── processed/
│   └── knowledge_base/
├── docs/
│   ├── business/
│   ├── product/
│   ├── project/
│   ├── technical/
│   └── testing/
├── notebooks/
├── reports/
├── src/
│   ├── analytics/
│   ├── ai/
│   └── app/
├── tests/
├── requirements.txt
├── requirements-local.txt
└── README.md
```

## Running Locally

Clone the repository:

```bash
git clone https://github.com/Shivyamahajan/macroops-ai.git
cd macroops-ai
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements-local.txt
```

Run the dashboard:

```powershell
streamlit run src/app/app.py
```

Some local GenAI functionality may require Ollama and the configured language model.

Run the FastAPI backend (in a separate terminal):

```powershell
uvicorn src.api.main:app --reload
```

Open the API documentation:

```text
http://127.0.0.1:8000/docs
```

## Documentation and Reports

- `docs/technical/` — Technical documentation and analysis.
- `docs/business/` — Industry and business analysis.
- `docs/product/` — Product requirements and design.
- `docs/testing/` — Testing documentation.
- `reports/MacroOps_AI_paper.pdf` — Project research paper.
- `reports/genai_evaluation_report.md` — GenAI evaluation.
- `reports/business_impact.md` — Business impact analysis.

## Limitations and Future Improvements

- Validate the platform with real operational data.
- Improve SLA model predictive performance.
- Improve GenAI retrieval and answer grounding.
- Conduct independent human evaluation and participant testing.
- Explore live data integration and real-time operational monitoring.
- Evaluate production security, reliability, and scalability.

## Author

**Shivya Mahajan**  
GitHub: [Shivyamahajan](https://github.com/Shivyamahajan)  
LinkedIn: [Profile](https://linkedin.com/in/sm27)