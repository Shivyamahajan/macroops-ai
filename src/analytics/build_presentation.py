
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
from pathlib import Path

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

BG = RGBColor(15, 23, 42)
ACCENT = RGBColor(56, 189, 248)
WHITE = RGBColor(241, 245, 249)
MUTED = RGBColor(148, 163, 184)

def add_slide(title, bullets=None, subtitle=None):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = BG

    bar = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, Inches(0.14), prs.slide_height
    )
    bar.fill.solid()
    bar.fill.fore_color.rgb = ACCENT
    bar.line.fill.background()

    box = slide.shapes.add_textbox(
        Inches(0.7), Inches(0.55), Inches(12), Inches(0.8)
    )
    p = box.text_frame.paragraphs[0]
    p.text = title
    p.font.size = Pt(30)
    p.font.bold = True
    p.font.color.rgb = WHITE

    if subtitle:
        sub = slide.shapes.add_textbox(
            Inches(0.75), Inches(1.45), Inches(11.8), Inches(0.6)
        )
        p = sub.text_frame.paragraphs[0]
        p.text = subtitle
        p.font.size = Pt(16)
        p.font.color.rgb = ACCENT

    if bullets:
        box = slide.shapes.add_textbox(
            Inches(0.9), Inches(2.1), Inches(11.6), Inches(4.7)
        )
        tf = box.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.15)
        tf.margin_right = Inches(0.15)

        for i, item in enumerate(bullets):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.text = item
            p.font.size = Pt(20)
            p.font.color.rgb = WHITE
            p.space_after = Pt(17)
            p.level = 0

    footer = slide.shapes.add_textbox(
        Inches(0.75), Inches(7.12), Inches(11.8), Inches(0.2)
    )
    p = footer.text_frame.paragraphs[0]
    p.text = "MACROOPS AI  |  Shivya Mahajan"
    p.font.size = Pt(9)
    p.font.color.rgb = MUTED

    return slide


# 1. Title slide
slide = prs.slides.add_slide(prs.slide_layouts[6])
slide.background.fill.solid()
slide.background.fill.fore_color.rgb = BG

box = slide.shapes.add_textbox(
    Inches(1), Inches(1.7), Inches(11.3), Inches(1.5)
)
p = box.text_frame.paragraphs[0]
p.text = "MacroOps AI"
p.font.size = Pt(46)
p.font.bold = True
p.font.color.rgb = ACCENT
p.alignment = PP_ALIGN.CENTER

box = slide.shapes.add_textbox(
    Inches(1.2), Inches(3.2), Inches(10.9), Inches(1.4)
)
p = box.text_frame.paragraphs[0]
p.text = (
    "Intelligent Operations Management for Quick-Commerce\n"
    "Using Generative AI, Machine Learning and Analytics"
)
p.font.size = Pt(23)
p.font.color.rgb = WHITE
p.alignment = PP_ALIGN.CENTER

box = slide.shapes.add_textbox(
    Inches(1), Inches(5.5), Inches(11.3), Inches(0.7)
)
p = box.text_frame.paragraphs[0]
p.text = "Presented by Shivya Mahajan  |  Mentor: Sagar Sakalley"
p.font.size = Pt(16)
p.font.color.rgb = MUTED
p.alignment = PP_ALIGN.CENTER


# 2–12. Project presentation
add_slide(
    "1. Project Overview",
    [
        "An intelligent operations monitoring and decision-support platform for quick-commerce.",
        "Combines analytics, machine learning, Generative AI and SOP-based assistance.",
        "Designed to help teams monitor delivery performance, identify exceptions and understand operational risks.",
        "Project period: September–November 2026."
    ]
)

add_slide(
    "2. Problem Statement",
    [
        "Quick-commerce operations involve multiple interconnected processes.",
        "Delayed picking, rider assignment delays and inventory issues can affect delivery SLAs.",
        "Operational teams need faster visibility into exceptions and their possible causes.",
        "The project demonstrates how analytics and AI can support operational decisions."
    ]
)

add_slide(
    "3. Objectives",
    [
        "Monitor key operational KPIs across stores and orders.",
        "Identify and classify operational exceptions.",
        "Demonstrate historical SLA breach-risk prediction.",
        "Provide natural-language answers using operational data.",
        "Retrieve relevant Standard Operating Procedures (SOPs)."
    ]
)

add_slide(
    "4. Dataset and Technology",
    [
        "Synthetic quick-commerce dataset containing 100,000 orders and 200,000 records.",
        "Data includes order, picking, delivery, inventory and workforce information.",
        "Backend: Python and FastAPI.",
        "Dashboard: Streamlit.",
        "Machine Learning: Scikit-learn, Logistic Regression and SHAP.",
        "GenAI: Ollama, Qwen 2.5, LangChain and ChromaDB."
    ]
)

add_slide(
    "5. System Architecture",
    [
        "Data layer: structured operational datasets and SOP knowledge files.",
        "Analytics layer: KPI calculations, exception analysis and business summaries.",
        "ML layer: historical SLA risk scoring and feature explanations.",
        "AI layer: operational Copilot and SOP retrieval assistant.",
        "Application layer: Streamlit dashboard supported by FastAPI endpoints."
    ]
)

add_slide(
    "6. Dashboard Modules",
    [
        "Operations Overview – key operational KPIs and store performance.",
        "Exception Management – visibility into operational exceptions.",
        "Inventory Status – inventory accuracy and missing-item indicators.",
        "SLA Risk Monitor – historical risk scores and explanations.",
        "AI Copilot – natural-language operational questions.",
        "SOP Assistant – retrieval of relevant operating procedures."
    ]
)

add_slide(
    "7. Operational Analytics",
    [
        "Total orders analysed: 100,000.",
        "Overall SLA breach rate: 89.67%.",
        "Average picking duration: 13.03 minutes.",
        "Inventory accuracy: 89.42%.",
        "Missing-item order rate: 11.68%.",
        "These figures describe the synthetic historical dataset, not live operations."
    ]
)

add_slide(
    "8. Machine Learning – SLA Risk",
    [
        "25,000 eligible records used for model development.",
        "Train: 17,500 | Validation: 2,500 | Test: 5,000.",
        "Logistic Regression selected using validation results.",
        "Held-out test ROC-AUC: 0.6197.",
        "SHAP explanations highlight factors influencing model predictions.",
        "Historical demonstration only; not a live prediction system."
    ]
)

add_slide(
    "9. Generative AI Capabilities",
    [
        "AI Copilot answers operational questions using project data.",
        "SOP Assistant retrieves relevant procedures from the knowledge base.",
        "Uses ChromaDB vector retrieval and the Qwen 2.5 language model.",
        "Evaluation: 50 held-out test questions.",
        "Test accuracy: 90% | Groundedness: 92%.",
        "SOP retrieval relevance: 88% | Mean response time: 4.5 seconds."
    ]
)

add_slide(
    "10. Business Impact Analysis",
    [
        "Established operational baseline metrics and an illustrative improvement scenario.",
        "Created a timing-study template covering four tasks and three participants.",
        "No measured time savings or productivity improvements are claimed.",
        "The framework can support future controlled evaluation with real users and measured data."
    ]
)

add_slide(
    "11. Limitations and Future Work",
    [
        "The project uses synthetic data rather than live business operations.",
        "The SLA model's test ROC-AUC is below the target of 0.80.",
        "GenAI evaluation metrics show scope for improving grounding and retrieval.",
        "Future work: real-time data integration and model improvement.",
        "Future work: human-reviewed evaluation and measured business-impact studies."
    ]
)

add_slide(
    "12. Conclusion",
    [
        "MacroOps AI brings operational analytics, ML risk scoring and GenAI assistance into one platform.",
        "It demonstrates an integrated approach to operational visibility and decision support.",
        "The project provides a foundation for further testing with real operational data.",
        "Thank you."
    ]
)

output = Path("reports/presentation/MacroOps_AI_Presentation.pptx")
output.parent.mkdir(parents=True, exist_ok=True)
prs.save(output)

print(f"Presentation created: {output.resolve()}")
print(f"Total slides: {len(prs.slides)}")
