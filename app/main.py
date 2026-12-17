
import sys
from pathlib import Path
import html

ROOT = Path(__file__).resolve().parent.parent

if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import streamlit as st
from collections import Counter
from datetime import datetime

from app.analyzer import analyze_incident


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="ThreatLens | Cybersecurity SOC",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

if "incident_history" not in st.session_state:
    st.session_state.incident_history = []

if "current_result" not in st.session_state:
    st.session_state.current_result = None



# ---------------- DESIGN SYSTEM ----------------

st.markdown("""
<style>


/* PREMIUM SIDEBAR */

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d1729 0%, #091321 100%);
    border-right: 1px solid #263b59;
}

.sidebar-brand {
    padding: 12px 4px 22px;
}

.sidebar-logo {
    font-size: 27px;
    font-weight: 800;
    letter-spacing: -1px;
    color: #f4f8ff;
}

.sidebar-logo span {
    color: #55a5ff;
}

.sidebar-tagline {
    color: #8198b9;
    font-size: 9px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-top: 7px;
}

.sidebar-section {
    color: #7892b6;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1.8px;
    margin: 18px 0 10px;
}

[data-testid="stSidebar"] div[role="radiogroup"] {
    gap: 8px;
}

[data-testid="stSidebar"] div[role="radiogroup"] label {
    background: #142239;
    border: 1px solid transparent;
    border-radius: 10px;
    padding: 10px 12px;
    transition: 0.2s ease;
}

[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    background: #1b304d;
    border-color: #34547b;
}

[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {
    background: linear-gradient(100deg, #173d69, #252d59);
    border: 1px solid #397ac0;
}

.sidebar-status {
    background: linear-gradient(145deg, #142b37, #10232f);
    border: 1px solid #245448;
    border-radius: 12px;
    padding: 14px;
    margin-top: 10px;
}

.sidebar-status-title {
    color: #e7f6f1;
    font-size: 12px;
    font-weight: 700;
}

.sidebar-status-detail {
    color: #8fb9ad;
    font-size: 10px;
    margin-top: 7px;
    line-height: 1.7;
}

.sidebar-version {
    color: #667e9e;
    font-size: 9px;
    letter-spacing: 1.3px;
    text-align: center;
    margin-top: 25px;
}

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #080e1b;
    --panel: #111c30;
    --panel2: #15233a;
    --border: #293e5b;
    --muted: #91a4c2;
    --text: #edf4ff;
    --blue: #4299ff;
    --purple: #8b7cff;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: var(--bg);
    color: var(--text);
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: #0d1728;
    border-right: 1px solid #24344e;
}

[data-testid="stSidebar"] * {
    color: #dce8fa;
}

.block-container {
    max-width: 1500px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

#MainMenu, footer {
    visibility: hidden;
}

/* BRAND */

.brand {
    font-size: 25px;
    font-weight: 800;
    color: white;
    letter-spacing: -1px;
}

.brand-icon {
    color: #63aaff;
}

.sidebar-caption {
    color: #7187a8;
    font-size: 10px;
    letter-spacing: 2px;
    font-weight: 700;
    margin-top: 5px;
}

/* PAGE HEADER */

.topline {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 22px;
}

.eyebrow {
    color: #76aaff;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.page-title {
    color: #f4f7ff;
    font-size: 31px;
    font-weight: 800;
    letter-spacing: -1px;
    margin: 5px 0;
}

.subtitle {
    color: #91a4c2;
    font-size: 13px;
}

.status-pill {
    display: inline-block;
    padding: 8px 13px;
    border-radius: 30px;
    color: #65e5ad;
    background: #10352f;
    border: 1px solid #1e6751;
    font-size: 11px;
    font-weight: 700;
}

/* METRIC CARDS */

.metric-card {
    background: linear-gradient(145deg, #15243c, #101a2d);
    border: 1px solid #293e5d;
    border-radius: 15px;
    padding: 19px;
    min-height: 125px;
    margin-bottom: 12px;
}

.metric-label {
    color: #9aacc7;
    font-size: 11px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.metric-number {
    color: #f5f8ff;
    font-size: 31px;
    font-weight: 800;
    margin-top: 12px;
}

.metric-note {
    color: #8298b8;
    font-size: 11px;
    margin-top: 3px;
}

/* PANELS */

.panel {
    background: #111c30;
    border: 1px solid #293d59;
    border-radius: 15px;
    padding: 21px;
    margin-bottom: 17px;
}

.panel-title {
    color: #f0f5ff;
    font-size: 16px;
    font-weight: 700;
    margin-bottom: 5px;
}

.panel-subtitle {
    color: #8195b5;
    font-size: 11px;
    margin-bottom: 17px;
}

/* HERO */

.hero {
    background: linear-gradient(115deg, #142c50, #1b2550, #302451);
    border: 1px solid #3a4d79;
    border-radius: 18px;
    padding: 27px;
    margin-bottom: 23px;
}

.hero-heading {
    color: white;
    font-size: 25px;
    font-weight: 800;
}

.hero-text {
    color: #b4c6e5;
    font-size: 13px;
    margin-top: 8px;
    line-height: 1.7;
}

/* SECTION HEADINGS */

.section-heading {
    color: #f0f5ff;
    font-size: 19px;
    font-weight: 750;
    margin: 20px 0 13px;
}

/* ANALYSIS RESULT CARDS */

.result-card {
    background: #14223a;
    border: 1px solid #304565;
    border-radius: 14px;
    padding: 18px;
    min-height: 110px;
}

.result-label {
    color: #91a5c4;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1px;
    text-transform: uppercase;
}

.result-value {
    color: white;
    font-size: 22px;
    font-weight: 800;
    margin-top: 12px;
}

/* EVIDENCE TAGS */

.evidence-tag {
    display: inline-block;
    color: #91c5ff;
    background: #142e4d;
    border: 1px solid #28517d;
    padding: 7px 11px;
    border-radius: 7px;
    margin: 4px 5px 4px 0;
    font-size: 12px;
}

/* INCIDENT HISTORY */

.history-item {
    background: #142239;
    border: 1px solid #2b405d;
    border-radius: 10px;
    padding: 13px;
    margin: 8px 0;
}

.history-title {
    color: #eaf2ff;
    font-size: 13px;
    font-weight: 700;
}

.history-meta {
    color: #879bb9;
    font-size: 11px;
    margin-top: 5px;
}

/* CUSTOM CHARTS */

.chart-panel {
    background: linear-gradient(145deg, #111e33, #101a2c);
    border: 1px solid #293e5b;
    border-radius: 15px;
    padding: 22px;
    min-height: 310px;
    margin-bottom: 17px;
}

.chart-title {
    color: #f0f5ff;
    font-size: 16px;
    font-weight: 750;
    margin-bottom: 5px;
}

.chart-subtitle {
    color: #8297b6;
    font-size: 11px;
    margin-bottom: 25px;
}

.bar-row {
    display: grid;
    grid-template-columns: 105px 1fr 25px;
    align-items: center;
    gap: 10px;
    margin: 19px 0;
}

.bar-label {
    color: #b9c9df;
    font-size: 11px;
    font-weight: 600;
}

.bar-track {
    height: 11px;
    background: #23334b;
    border-radius: 20px;
    overflow: hidden;
}

.bar-fill {
    height: 100%;
    border-radius: 20px;
}

.bar-count {
    color: #eaf2ff;
    font-size: 12px;
    font-weight: 700;
    text-align: right;
}

.chart-empty {
    color: #91a5c4;
    padding: 30px 0;
    font-size: 13px;
}

/* TEXT INPUT */

.stTextArea textarea {
    background: #0b1526 !important;
    color: white !important;
    border: 1px solid #344967 !important;
    border-radius: 10px !important;
    line-height: 1.6 !important;
}

.stTextArea textarea:focus {
    border-color: #5b9cff !important;
    box-shadow: 0 0 0 1px #5b9cff !important;
}

/* BUTTONS */

.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(100deg, #2677ed, #6758e8);
    color: white;
    border: 0;
    border-radius: 9px;
    min-height: 44px;
    font-weight: 700;
    transition: 0.2s;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    color: white;
    border: 1px solid #8abaff;
    filter: brightness(1.12);
}

/* STREAMLIT CONTAINERS */

div[data-testid="stVerticalBlockBorderWrapper"] {
    border-color: #2b405e !important;
    border-radius: 13px !important;
}

div[data-testid="stAlert"] {
    border-radius: 10px;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #687e9e;
    font-size: 10px;
    letter-spacing: 1px;
    padding-top: 35px;
}

</style>
""", unsafe_allow_html=True)



# ---------------- HELPERS ----------------

def safe(value):
    return html.escape(str(value))


def metric_card(label, number, note):
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">{safe(label)}</div>
        <div class="metric-number">{safe(number)}</div>
        <div class="metric-note">{safe(note)}</div>
    </div>
    """, unsafe_allow_html=True)


def result_card(label, value):
    st.markdown(f"""
    <div class="result-card">
        <div class="result-label">{safe(label)}</div>
        <div class="result-value">{safe(value)}</div>
    </div>
    """, unsafe_allow_html=True)



def custom_bar_chart(title, subtitle, data, colors):
    maximum = max(data.values(), default=0)

    rows = ""

    for label, value in data.items():
        width = (value / maximum * 100) if maximum else 0
        color = colors.get(label, "#4299ff")

        rows += (
            f'<div class="bar-row">'
            f'<div class="bar-label">{safe(label)}</div>'
            f'<div class="bar-track">'
            f'<div class="bar-fill" style="width:{width}%; background:{color};"></div>'
            f'</div>'
            f'<div class="bar-count">{value}</div>'
            f'</div>'
        )

    if maximum == 0:
        rows = '<div class="chart-empty">No incident data available yet.</div>'

    chart_html = (
        '<div class="chart-panel">'
        f'<div class="chart-title">{safe(title)}</div>'
        f'<div class="chart-subtitle">{safe(subtitle)}</div>'
        f'{rows}'
        '</div>'
    )

    st.markdown(chart_html, unsafe_allow_html=True)




def show_header(title, subtitle):
    st.markdown(f"""
    <div class="topline">
        <div>
            <div class="eyebrow"> INTELLIGENT THREAT ANALYSIS </div>
            <div class="page-title">{safe(title)}</div>
            <div class="subtitle">{safe(subtitle)}</div>
        </div>
        <div class="status-pill">● ENGINE ONLINE</div>
    </div>
    """, unsafe_allow_html=True)



# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown("""
    <div class="sidebar-brand">
        <div class="sidebar-logo">
            <span>◈</span> ThreatLens
        </div>
        <div class="sidebar-tagline">
            CYBERSECURITY INTELLIGENCE
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown(
        '<div class="sidebar-section">WORKSPACE</div>',
        unsafe_allow_html=True
    )

    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "Incident Analyzer",
            "About ThreatLens"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown(
        '<div class="sidebar-section">SYSTEM STATUS</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="sidebar-status">
        <div class="sidebar-status-title">
            🟢 Analysis Engine Online
        </div>
        <div class="sidebar-status-detail">
            Detection Mode: Rule-based<br>
            Incident Analysis: Available<br>
            Platform Status: Operational
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="sidebar-version">
        THREATLENS • VERSION 2.0<br>
        SECURITY INTELLIGENCE PLATFORM
    </div>
    """, unsafe_allow_html=True)


# ---------------- DASHBOARD ----------------

if page == "Dashboard":
    show_header(
        "Security Overview",
        "Monitor incidents, review threat activity and investigate potential risks."
    )

    history = st.session_state.incident_history

    total = len(history)
    high = sum(1 for item in history if item["severity"] == "high")
    medium = sum(1 for item in history if item["severity"] == "medium")
    low = sum(1 for item in history if item["severity"] == "low")

    st.markdown("""
    <div class="hero">
        <div class="eyebrow">SECURITY INTELLIGENCE PLATFORM</div>
        <div class="hero-heading">Your Security Operations Center</div>
        <div class="hero-text">
            Analyze suspicious activity, identify potential threats,
            review evidence and generate actionable incident response guidance.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-heading">Platform Overview</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card("Total Analyzed", total, "Current session")
    with c2:
        metric_card("High Severity", high, "Requires attention")
    with c3:
        metric_card("Medium Severity", medium, "Needs review")
    with c4:
        metric_card("Low Severity", low, "Lower priority")

    left, right = st.columns([1.15, 0.85])

    with left:
        category_counts = Counter(
            item["category"].replace("_", " ").title()
            for item in history
        )

        category_colors = {
            "Phishing": "#4da3ff",
            "Malware Alert": "#a78bfa",
            "Account Compromise": "#f87171",
            "Data Exposure": "#fbbf24",
            "Network Anomaly": "#34d399",
            "Ambiguous": "#94a3b8"
        }

        custom_bar_chart(
            "Threat Distribution",
            "Incidents grouped by detected category",
            dict(category_counts),
            category_colors
        )

    with right:
        severity_counts = {
            "High": high,
            "Medium": medium,
            "Low": low
        }

        severity_colors = {
            "High": "#f87171",
            "Medium": "#fbbf24",
            "Low": "#34d399"
        }

        custom_bar_chart(
            "Severity Breakdown",
            "Current session risk overview",
            severity_counts,
            severity_colors
        )

    st.markdown(
        '<div class="section-heading">Recent Incidents</div>',
        unsafe_allow_html=True
    )

    if history:
        for item in reversed(history[-5:]):
            st.markdown(f"""
            <div class="history-item">
                <div class="history-title">{safe(item['category'].replace('_', ' ').title())}</div>
                <div class="history-meta">
                    {safe(item['time'])} &nbsp; • &nbsp;
                    Severity: {safe(item['severity'].upper())}
                    &nbsp; • &nbsp; {len(item['evidence'])} indicators
                </div>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.info("Your recent incident activity will appear here.")

    if st.button("＋ Analyze a New Incident", use_container_width=True):
        st.session_state.current_result = None
        st.session_state.workspace = "Incident Analyzer"
        st.rerun()


# ---------------- INCIDENT ANALYZER ----------------

elif page == "Incident Analyzer":
    show_header(
        "Incident Analyzer",
        "Investigate suspicious events and generate a preliminary security assessment."
    )

    st.markdown("""
    <div class="panel">
        <div class="panel-title">◈ Incident Investigation Workspace</div>
        <div class="panel-subtitle">
            Provide incident details to identify potential security threats.
        </div>
    </div>
    """, unsafe_allow_html=True)

    with st.form("incident_form"):
        incident = st.text_area(
            "INCIDENT DESCRIPTION",
            height=175,
            placeholder=(
                "Example: An employee received an email claiming to be "
                "from the IT department. It requested an urgent password "
                "reset through an unfamiliar website. After entering "
                "credentials, an unknown login was detected..."
            )
        )

        submitted = st.form_submit_button(
            "🔍  Analyze Security Incident",
            use_container_width=True
        )

    if submitted:
        if not incident.strip():
            st.warning("Please enter an incident description.")
        else:
            try:
                result = analyze_incident(incident)
                st.session_state.current_result = result

                st.session_state.incident_history.append({
                    "category": result["category"],
                    "severity": result["severity"],
                    "evidence": result["evidence"],
                    "time": datetime.now().strftime("%d %b %Y, %I:%M %p"),
                    "description": incident
                })
            except ValueError as error:
                st.error(str(error))

    result = st.session_state.current_result

    if result:
        st.markdown(
            '<div class="section-heading">Analysis Results</div>',
            unsafe_allow_html=True
        )

        a, b, c = st.columns(3)

        with a:
            result_card(
                "Threat Category",
                result["category"].replace("_", " ").title()
            )
        with b:
            result_card("Severity Level", result["severity"].upper())
        with c:
            result_card(
                "Escalation",
                "Required" if result["escalation_required"] else "Not Required"
            )

        if result["severity"] == "high":
            st.error("HIGH PRIORITY — This incident requires immediate review.")
        elif result["severity"] == "medium":
            st.warning("MEDIUM PRIORITY — Further investigation is recommended.")
        else:
            st.success("LOW PRIORITY — No high-risk indicators were identified.")

        left, right = st.columns([1, 1])

        with left:
            st.markdown('<div class="panel">', unsafe_allow_html=True)
            st.markdown(
                '<div class="panel-title">◈ Evidence Indicators</div>',
                unsafe_allow_html=True
            )

            if result["evidence"]:
                for evidence in result["evidence"]:
                    st.markdown(
                        f'<span class="evidence-tag">{safe(evidence)}</span>',
                        unsafe_allow_html=True
                    )
            else:
                st.info("No recognized indicators detected.")

            st.markdown('</div>', unsafe_allow_html=True)

        with right:
            st.markdown('<div class="panel">', unsafe_allow_html=True)
            st.markdown(
                '<div class="panel-title">Incident Explanation</div>',
                unsafe_allow_html=True
            )
            st.write(result["explanation"])
            st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown(
            '<div class="panel-title">Recommended Response Actions</div>',
            unsafe_allow_html=True
        )

        for index, action in enumerate(result["recommended_actions"], 1):
            st.markdown(f"**{index}.** {action}")

        st.markdown('</div>', unsafe_allow_html=True)

        with st.expander("Assessment Notes and Limitations"):
            st.info(result["uncertainty_notes"])

        if st.button("Clear Current Results"):
            st.session_state.current_result = None
            st.rerun()


# ---------------- ABOUT ----------------

else:
    show_header(
        "About ThreatLens",
        "Understanding the platform, its capabilities and limitations."
    )

    st.markdown("""
    <div class="hero">
        <div class="hero-heading">Making Security Incidents Easier to Understand</div>
        <div class="hero-text">
            ThreatLens is a cybersecurity incident analysis prototype
            designed to classify suspicious incident descriptions,
            identify matching indicators and recommend response actions.
        </div>
    </div>
    """, unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    with c1:
        st.markdown("""
        <div class="panel">
            <div class="panel-title">⌕ Threat Classification</div>
            <div class="hero-text">
                Identifies potential phishing, malware, account compromise,
                data exposure and network anomalies.
            </div>
        </div>
        <div class="panel">
            <div class="panel-title">◈ Evidence Detection</div>
            <div class="hero-text">
                Highlights matching keywords and indicators from
                submitted incident descriptions.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="panel">
            <div class="panel-title">⚡ Severity Assessment</div>
            <div class="hero-text">
                Assigns preliminary high, medium or low severity
                using transparent keyword rules.
            </div>
        </div>
        <div class="panel">
            <div class="panel-title">✓ Response Recommendations</div>
            <div class="hero-text">
                Provides suggested actions to support further
                investigation and incident response.
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.warning(
        "ThreatLens currently uses rule-based detection. "
        "It is an educational prototype, not a certified security product "
        "or a replacement for professional security investigation."
    )


# ---------------- FOOTER ----------------

st.markdown("""
<div class="footer">
    THREATLENS • CYBERSECURITY INCIDENT INTELLIGENCE
    <br><br>
    BUILT WITH PYTHON + STREAMLIT
</div>
""", unsafe_allow_html=True)
