# MacroOps AI – Project Demo Script

**Presenter:** Shivya Mahajan  
**Project:** MacroOps AI  
**Estimated duration:** 7–10 minutes

## 1. Introduction

Hello, I am Shivya Mahajan.

Today, I will demonstrate MacroOps AI, an intelligent operations management platform for quick-commerce.

The project combines operational analytics, machine learning and Generative AI to help monitor performance, identify exceptions and provide decision support.

The platform uses a synthetic historical dataset and is intended as a demonstration, not a live business system.

## 2. Operations Overview

Start on the Operations Overview dashboard.

This page provides a summary of operational performance, including order volume, SLA performance and other key indicators.

The dataset contains 100,000 orders. The overall SLA breach rate is approximately 89.67%.

These figures help demonstrate how operational teams can monitor performance from a central dashboard.

## 3. Exception Management

Open Exception Management.

This module provides visibility into operational exceptions and helps identify areas that may require attention.

Explain how exception categories and severity can help teams prioritise investigation.

## 4. Inventory Status

Open Inventory Status.

This page highlights inventory-related indicators, including inventory accuracy and missing-item information.

The historical dataset shows inventory accuracy of approximately 89.42%.

## 5. SLA Risk Monitor

Open SLA Risk Monitor.

This module demonstrates machine-learning-based SLA risk scoring.

The model is Logistic Regression, evaluated on a held-out test dataset of 5,000 records.

Show the risk categories and individual order explanations.

Explain that SHAP helps identify the factors contributing to model predictions.

**Important:** These are historical demonstration predictions, not live forecasts.

## 6. AI Copilot

Open AI Copilot.

Demonstrate a question such as:

"What is the overall SLA breach rate?"

The assistant can answer questions using the project's operational data.

You can also ask about a particular store to demonstrate store-level insights.

## 7. SOP Assistant

Open SOP Assistant.

Ask a question such as:

"What should be done when an order has missing items?"

Show the retrieved procedure and explain how the assistant uses the SOP knowledge base to provide relevant guidance.

## 8. Technology and Architecture

Briefly explain the technology stack:

- Python for data processing and application logic.
- Streamlit for the dashboard.
- FastAPI for backend APIs.
- Scikit-learn for machine learning.
- SHAP for model explanations.
- ChromaDB and LangChain for document retrieval.
- Ollama with Qwen 2.5 for local language-model inference.

## 9. Limitations and Conclusion

The project currently uses synthetic historical data. It is not connected to live quick-commerce operations.

The model and GenAI evaluation results also indicate opportunities for improvement.

To conclude, MacroOps AI demonstrates how analytics, machine learning and Generative AI can be integrated into a single operational decision-support platform.

Thank you for watching.