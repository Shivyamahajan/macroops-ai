
"""
MacroOps AI â€” Main Streamlit Application
Author: Shivya
Date: October 2026
"""

from pathlib import Path

import streamlit as st

APP_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = APP_DIR.parent.parent

if str(PROJECT_ROOT) not in __import__("sys").path:
    __import__("sys").path.insert(0, str(PROJECT_ROOT))

st.set_page_config(
    page_title="MacroOps AI",
    page_icon="📦",
    layout="wide",
)

@st.cache_data(ttl=300)
def get_store_options():
    from src.analytics.load_data import load_all

    data = load_all()
    stores = sorted(
        data["orders"]["store_id"].dropna().astype(str).unique()
    )
    return ["All Stores"] + stores


st.sidebar.header("Global Filters")

st.sidebar.selectbox(
    "Store Filter",
    options=get_store_options(),
    index=0,
    key="global_store_filter",
)

overview_page = st.Page(
    str(APP_DIR / "pages" / "page_01_overview.py"),
    title="Operations Overview",
    icon="📊",
    default=True,
)

exceptions_page = st.Page(
    str(APP_DIR / "pages" / "page_02_exceptions.py"),
    title="Exception Management",
    icon="🚨",
)

inventory_page = st.Page(
    str(APP_DIR / "pages" / "page_03_inventory.py"),
    title="Inventory Status",
    icon="📦",
)
sla_risk_page = st.Page(
    str(APP_DIR / "pages" / "page_04_sla_risk.py"),
    title="SLA Risk Monitor",
    icon="🔮",
)
copilot_page = st.Page(
    str(APP_DIR / "pages" / "page_05_copilot.py"),
    title="AI Copilot",
    icon="🤖",
)

sop_page = st.Page(
    str(APP_DIR / "pages" / "page_06_sop.py"),
    title="SOP Assistant",
    icon="📚",
)

navigation = st.navigation(
    [
        overview_page,
        exceptions_page,
        inventory_page,
        sla_risk_page,
        copilot_page,
        sop_page,
    ]
)

navigation.run()

