"""Select the best available SOP assistant."""

def create_sop_assistant():
    try:
        from src.ai.rag_pipeline import SOPAssistant
        return SOPAssistant()
    except Exception as exc:
        print(f"Full SOP assistant unavailable; using lightweight fallback: {exc}")

    from src.ai.sop_lite import LiteSOPAssistant
    return LiteSOPAssistant()
