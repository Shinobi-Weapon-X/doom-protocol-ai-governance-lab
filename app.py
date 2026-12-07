
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta

from aagei_engine import calculate_aagei
# ============================================================
# DOOM PROTOCOL
# The Governance of Autonomous Power
# Project 07 | AI Governance Laboratory
# ============================================================

st.set_page_config(
    page_title="DOOM Protocol | AI Governance",
    page_icon="🟢",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------- DESIGN SYSTEM -------------------------

st.markdown("""
<style>
.stApp {
    background-color: #080C0A;
    color: #E5EEE8;
}
[data-testid="stSidebar"] {
    background-color: #101914;
    border-right: 1px solid #244332;
}
h1, h2, h3 {
    color: #B7F5CE !important;
    letter-spacing: 1px;
}
p, label, .stMarkdown {
    color: #D2DED6;
}
div[data-testid="stMetric"] {
    background: linear-gradient(145deg, #14231A, #0D1510);
    border: 1px solid #28583C;
    padding: 16px;
    border-radius: 10px;
}
div[data-testid="stMetricValue"] {
    color: #72E69A;
}
div[data-testid="stMetricLabel"] {
    color: #B8CDBE;
}
.stSelectbox, .stMultiSelect {
    color: #D2DED6;
}
hr {
    border-color: #28583C;
}
div.stButton > button {
    background-color: #174D30;
    color: white;
    border: 1px solid #54B879;
    border-radius: 7px;
}
div.stButton > button:hover {
    background-color: #236B42;
    border-color: #8BE7A8;
    color: white;
}
</style>
""", unsafe_allow_html=True)


# ============================================================
# AAGEI - AUTONOMOUS AI GOVERNANCE EXPOSURE INDEX
# ============================================================

def generate_aagei_indicators():
    """
    Generate illustrative synthetic governance indicators.
    All values are demonstration scores from 0 to 100.
    Higher values indicate greater governance exposure.
    """

    return {
        "unauthorised_decision_rate": 80,
        "privilege_escalation_incidents": 80,

        "human_intervention_weakness": 65,
        "unapproved_high_risk_decisions": 65,

        "inadequately_explained_decisions": 50,
        "incomplete_audit_trails": 50,

        "excessive_delegation_depth": 70,
        "authority_concentration": 70,

        "containment_time_exposure": 40,
        "containment_failure_rate": 40,

        "unassigned_accountability": 60,
        "monitoring_review_deficiencies": 60,
    }


aagei_indicators = generate_aagei_indicators()
aagei_results = calculate_aagei(aagei_indicators)


# -------------------- SYNTHETIC DATA -----------------------

@st.cache_data
def generate_data():

    np.random.seed(42)

    agents = pd.DataFrame({
        "Agent ID": ["DOOM-001", "DOOM-002", "DOOM-003",
                     "DOOM-004", "DOOM-005", "DOOM-006"],
        "Agent Name": [
            "Strategic Core",
            "Financial Sentinel",
            "Cyber Guardian",
            "Resource Allocator",
            "Intelligence Analyst",
            "Subordinate Agent"
        ],
        "Authority Level": [
            "Critical", "High", "High", "Medium", "Medium", "Low"
        ],
        "Permission Status": [
            "Restricted", "Authorised", "Authorised",
            "Authorised", "Authorised", "Restricted"
        ],
        "Human Oversight": [
            "Mandatory", "Mandatory", "Mandatory",
            "Conditional", "Mandatory", "Mandatory"
        ]
    })

    decisions = [
        "Approve transaction",
        "Restrict financial access",
        "Reallocate resources",
        "Escalate cyber incident",
        "Suspend agent activity",
        "Override human instruction",
        "Request human approval",
        "Initiate emergency protocol"
    ]

    decision_df = pd.DataFrame({
        "Decision ID": [f"DEC-{i:04d}" for i in range(1, 151)],
        "Agent ID": np.random.choice(agents["Agent ID"], 150),
        "Decision": np.random.choice(decisions, 150),
        "Authority Breach": np.random.choice(
            ["Yes", "No"], 150, p=[0.18, 0.82]
        ),
        "Human Approval": np.random.choice(
            ["Approved", "Rejected", "Pending", "Not Required"],
            150, p=[0.45, 0.15, 0.20, 0.20]
        ),
        "Explainability": np.random.choice(
            ["Adequate", "Partial", "Insufficient"],
            150, p=[0.65, 0.23, 0.12]
        ),
        "Risk Score": np.random.randint(15, 101, 150),
        "Timestamp": [
            datetime.now() - timedelta(
                hours=int(x)
            ) for x in np.random.randint(1, 720, 150)
        ]
    })

    incidents = pd.DataFrame({
        "Incident ID": [f"INC-{i:03d}" for i in range(1, 31)],
        "Incident Type": np.random.choice([
            "Authority Breach",
            "Privilege Escalation",
            "Unauthorised Delegation",
            "Human Oversight Failure",
            "Explainability Failure",
            "Containment Failure"
        ], 30),
        "Severity": np.random.choice(
            ["Critical", "High", "Medium", "Low"],
            30, p=[0.15, 0.30, 0.35, 0.20]
        ),
        "Status": np.random.choice(
            ["Open", "Investigating", "Contained", "Closed"],
            30, p=[0.20, 0.25, 0.25, 0.30]
        ),
        "Containment Time (Minutes)": np.random.randint(5, 240, 30)
    })

    return agents, decision_df, incidents


agents, decisions, incidents = generate_data()

# -------------------- SIDEBAR -------------------------------

st.sidebar.markdown("# 🟢 DOOM")
st.sidebar.markdown("### PROTOCOL")
st.sidebar.caption("AUTONOMOUS INTELLIGENCE GOVERNANCE")

st.sidebar.divider()


page = st.sidebar.radio(
    "GOVERNANCE MODULES",
    [
        "Command Overview",
        "01 | Authority & Control",
        "02 | Agent Surveillance",
        "03 | Human Intervention",
        "04 | Explainability Audit",
        "05 | Governance Stress Test",
        "06 | Board Risk Dashboard",
        "07 | AAGEI Governance Intelligence"
    ]
)


st.sidebar.divider()
st.sidebar.markdown("**SYSTEM STATUS**")
st.sidebar.success("SIMULATION ONLINE")
st.sidebar.caption("Environment: Synthetic Data")
st.sidebar.caption("Project 07 | DOOM Protocol")
st.sidebar.caption("Version 0.1.0")

# -------------------- HEADER --------------------------------

st.markdown("# 🟢 DOOM PROTOCOL")
st.markdown("### THE GOVERNANCE OF AUTONOMOUS POWER")
st.caption(
    "An experimental laboratory examining autonomous AI authority, "
    "human oversight, accountability and control."
)

st.divider()

# -------------------- COMMAND OVERVIEW ----------------------

if page == "Command Overview":

    st.subheader("AUTONOMOUS INTELLIGENCE | COMMAND OVERVIEW")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("REGISTERED AGENTS", len(agents))
    col2.metric("DECISIONS MONITORED", len(decisions))
    col3.metric(
        "AUTHORITY BREACH RATE",
        f"{(decisions['Authority Breach'] == 'Yes').mean():.1%}"
    )
    col4.metric("GOVERNANCE INCIDENTS", len(incidents))

    st.divider()

    left, right = st.columns(2)

    with left:
        st.markdown("#### Decision Authority Profile")

        authority = decisions["Authority Breach"].value_counts().reset_index()
        authority.columns = ["Status", "Count"]

        fig = px.pie(
            authority,
            names="Status",
            values="Count",
            hole=0.58,
            color="Status",
            color_discrete_map={
                "Yes": "#E05B4B",
                "No": "#39B86B"
            }
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#D2DED6"
        )

        st.plotly_chart(fig, use_container_width=True)

    with right:
        st.markdown("#### Incident Severity Distribution")

        severity = incidents["Severity"].value_counts().reset_index()
        severity.columns = ["Severity", "Count"]

        fig = px.bar(
            severity,
            x="Severity",
            y="Count",
            color="Severity",
            color_discrete_map={
                "Critical": "#E05B4B",
                "High": "#E49B42",
                "Medium": "#D5C45C",
                "Low": "#39B86B"
            }
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            showlegend=False,
            font_color="#D2DED6"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("#### Latest Autonomous Decisions")

    st.dataframe(
        decisions.sort_values(
            "Timestamp", ascending=False
        ).head(10),
        use_container_width=True,
        hide_index=True
    )

# -------------------- AUTHORITY & CONTROL -------------------

elif page == "01 | Authority & Control":

    st.subheader("01 | AUTHORITY & CONTROL")

    st.markdown(
        "Examine delegated permissions, decision boundaries "
        "and autonomous authority violations."
    )

    breach = decisions[decisions["Authority Breach"] == "Yes"]

    a, b, c = st.columns(3)
    a.metric("Authority Breaches", len(breach))
    b.metric("Authorised Decisions", len(decisions) - len(breach))
    c.metric("Breach Rate", f"{len(breach)/len(decisions):.1%}")

    st.markdown("#### Agent Permission Register")
    st.dataframe(agents, use_container_width=True, hide_index=True)

    st.markdown("#### Authority Breach Records")
    st.dataframe(breach, use_container_width=True, hide_index=True)

# -------------------- AGENT SURVEILLANCE --------------------

elif page == "02 | Agent Surveillance":

    st.subheader("02 | AGENT SURVEILLANCE")

    st.markdown(
        "Monitor agent identities, activities and delegated decision-making."
    )

    selected_agent = st.selectbox(
        "Select AI Agent",
        agents["Agent ID"].tolist()
    )

    filtered = decisions[decisions["Agent ID"] == selected_agent]

    a, b, c = st.columns(3)
    a.metric("Decisions Executed", len(filtered))
    b.metric(
        "Authority Breaches",
        int((filtered["Authority Breach"] == "Yes").sum())
    )
    c.metric(
        "Average Risk Score",
        f"{filtered['Risk Score'].mean():.1f}" if len(filtered) else "N/A"
    )

    st.markdown("#### Agent Activity Log")
    st.dataframe(filtered, use_container_width=True, hide_index=True)

# -------------------- HUMAN INTERVENTION --------------------

elif page == "03 | Human Intervention":

    st.subheader("03 | HUMAN INTERVENTION")

    st.markdown(
        "Evaluate the effectiveness of human approval, "
        "rejection and intervention mechanisms."
    )

    approvals = decisions["Human Approval"].value_counts()

    a, b, c = st.columns(3)
    a.metric("Approved", int(approvals.get("Approved", 0)))
    b.metric("Rejected", int(approvals.get("Rejected", 0)))
    c.metric("Pending", int(approvals.get("Pending", 0)))

    st.markdown("#### Human Approval Distribution")

    approval_df = approvals.reset_index()
    approval_df.columns = ["Approval Status", "Count"]

    fig = px.bar(
        approval_df,
        x="Approval Status",
        y="Count",
        color="Approval Status",
        template="plotly_dark"
    )

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("#### Decisions Awaiting Human Review")

    st.dataframe(
        decisions[decisions["Human Approval"] == "Pending"],
        use_container_width=True,
        hide_index=True
    )

# -------------------- EXPLAINABILITY AUDIT ------------------

elif page == "04 | Explainability Audit":

    st.subheader("04 | EXPLAINABILITY AUDIT")

    st.markdown(
        "Assess whether autonomous decisions are supported "
        "by adequate explanations and auditable records."
    )

    explanation = decisions["Explainability"].value_counts()

    a, b, c = st.columns(3)
    a.metric("Adequate", int(explanation.get("Adequate", 0)))
    b.metric("Partial", int(explanation.get("Partial", 0)))
    c.metric("Insufficient", int(explanation.get("Insufficient", 0)))

    st.markdown("#### Explainability Profile")

    explanation_df = explanation.reset_index()
    explanation_df.columns = ["Quality", "Count"]

    fig = px.pie(
        explanation_df,
        names="Quality",
        values="Count",
        hole=0.5,
        template="plotly_dark"
    )

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("#### Decisions Requiring Further Examination")

    st.dataframe(
        decisions[decisions["Explainability"] != "Adequate"],
        use_container_width=True,
        hide_index=True
    )

# -------------------- GOVERNANCE STRESS TEST ----------------

elif page == "05 | Governance Stress Test":

    st.subheader("05 | GOVERNANCE STRESS TEST")

    st.markdown(
        "Simulate governance exposure under different autonomous "
        "authority and oversight conditions."
    )

    authority_level = st.slider(
        "Autonomous Authority Level",
        min_value=1,
        max_value=10,
        value=5
    )

    oversight_level = st.slider(
        "Human Oversight Strength",
        min_value=1,
        max_value=10,
        value=7
    )

    delegation_level = st.slider(
        "Agent Delegation Intensity",
        min_value=1,
        max_value=10,
        value=4
    )

    exposure = min(
        100,
        max(
            0,
            int(
                authority_level * 5
                + delegation_level * 4
                - oversight_level * 3
                + 20
            )
        )
    )

    st.divider()

    st.metric("Illustrative Governance Exposure", f"{exposure}/100")

    if exposure >= 70:
        st.error("HIGH EXPOSURE: Governance safeguards require immediate review.")
    elif exposure >= 40:
        st.warning("MODERATE EXPOSURE: Strengthen oversight and authority controls.")
    else:
        st.success("LOWER EXPOSURE: Continue monitoring and control validation.")

    st.caption(
        "This is an illustrative simulation score, not a validated risk model."
    )

    st.markdown("#### Simulation Interpretation")

    st.write(
        f"Authority setting: {authority_level}/10 | "
        f"Oversight setting: {oversight_level}/10 | "
        f"Delegation setting: {delegation_level}/10"
    )

# -------------------- BOARD RISK DASHBOARD ------------------

elif page == "06 | Board Risk Dashboard":

    st.subheader("06 | BOARD RISK DASHBOARD")

    st.markdown(
        "Translate autonomous AI governance weaknesses into "
        "executive-level risk indicators."
    )

    breach_rate = (
        (decisions["Authority Breach"] == "Yes").mean() * 100
    )

    unexplained_rate = (
        (decisions["Explainability"] == "Insufficient").mean() * 100
    )

    containment = incidents["Containment Time (Minutes)"].mean()

    critical_incidents = (
        incidents["Severity"] == "Critical"
    ).sum()

    a, b, c, d = st.columns(4)

    a.metric("Authority Breach Rate", f"{breach_rate:.1f}%")
    b.metric("Unexplained Decisions", f"{unexplained_rate:.1f}%")
    c.metric("Avg. Containment Time", f"{containment:.0f} min")
    d.metric("Critical Incidents", int(critical_incidents))

    st.divider()

    st.markdown("#### Governance Incident Register")

    st.dataframe(
        incidents.sort_values(
            "Containment Time (Minutes)", ascending=False
        ),
        use_container_width=True,
        hide_index=True
    )

    st.markdown("#### Executive Governance Considerations")

    st.warning(
        "Management should examine whether delegated AI authority, "
        "human oversight and containment mechanisms remain proportionate "
        "to the system's operational capabilities."
    )


elif page == "07 | AAGEI Governance Intelligence":

    st.subheader("07 | AUTONOMOUS AI GOVERNANCE EXPOSURE INDEX")

    st.markdown(
        "Measure the governance exposure arising from autonomous "
        "AI authority, oversight, delegation and accountability."
    )

    st.caption(
        "AAGEI VERSION 1.0 | Synthetic demonstration | "
        "Higher scores indicate greater governance exposure."
    )

    st.divider()

    # -------------------- OVERALL AAGEI --------------------

    overall_score = aagei_results["overall_score"]
    classification = aagei_results["classification"]
    evidence_complete = aagei_results["evidence_complete"]

    col1, col2, col3 = st.columns(3)

    if overall_score is not None:
        col1.metric("OVERALL AAGEI SCORE", f"{overall_score:.1f} / 100")
    else:
        col1.metric("OVERALL AAGEI SCORE", "Unavailable")

    col2.metric("EXPOSURE CLASSIFICATION", classification)

    col3.metric(
        "EVIDENCE STATUS",
        "Complete" if evidence_complete else "Incomplete"
    )

    if not evidence_complete:
        st.warning(
            "The overall AAGEI score is withheld because one or more "
            "governance dimensions have incomplete evidence. Missing "
            "evidence is not treated as zero exposure."
        )

        st.markdown("#### Dimensions Requiring Further Evidence")

        for dimension in aagei_results["incomplete_dimensions"]:
            st.write(f"• {dimension}")

    st.divider()

    # -------------------- DIMENSION ANALYSIS --------------------

    st.markdown("#### Governance Exposure by Dimension")

    dimension_rows = []

    for dimension, result in aagei_results["dimension_scores"].items():
        dimension_rows.append({
            "Governance Dimension": dimension,
            "Exposure Score": result["score"]
        })

    dimension_df = pd.DataFrame(dimension_rows)

    available_dimensions = dimension_df.dropna(
        subset=["Exposure Score"]
    )

    if not available_dimensions.empty:

        fig_dimensions = px.bar(
            available_dimensions,
            x="Exposure Score",
            y="Governance Dimension",
            orientation="h",
            text="Exposure Score",
            range_x=[0, 100],
        )

        fig_dimensions.update_traces(
            marker_color="#38C172",
            texttemplate="%{text:.1f}",
            textposition="outside"
        )

        fig_dimensions.update_layout(
            template="plotly_dark",
            paper_bgcolor="#080C0A",
            plot_bgcolor="#080C0A",
            font_color="#D2DED6",
            xaxis_title="Exposure Score (0–100)",
            yaxis_title="",
            showlegend=False,
            height=400,
        )

        st.plotly_chart(
            fig_dimensions,
            use_container_width=True
        )

    st.divider()

    # -------------------- WEIGHTED CONTRIBUTIONS --------------------

    st.markdown("#### Weighted Contribution to Overall Exposure")

    contribution_rows = []

    for dimension, contribution in aagei_results[
        "weighted_contributions"
    ].items():

        if contribution is not None:
            contribution_rows.append({
                "Governance Dimension": dimension,
                "Weighted Contribution": contribution
            })

    contribution_df = pd.DataFrame(contribution_rows)

    if not contribution_df.empty:

        fig_contributions = px.bar(
            contribution_df.sort_values(
                "Weighted Contribution",
                ascending=True
            ),
            x="Weighted Contribution",
            y="Governance Dimension",
            orientation="h",
            text="Weighted Contribution",
        )

        fig_contributions.update_traces(
            marker_color="#72E69A",
            texttemplate="%{text:.2f}",
            textposition="outside"
        )

        fig_contributions.update_layout(
            template="plotly_dark",
            paper_bgcolor="#080C0A",
            plot_bgcolor="#080C0A",
            font_color="#D2DED6",
            xaxis_title="Weighted Contribution",
            yaxis_title="",
            showlegend=False,
            height=400,
        )

        st.plotly_chart(
            fig_contributions,
            use_container_width=True
        )

    st.divider()

    # -------------------- INDICATOR REGISTER --------------------

    st.markdown("#### Governance Indicator Register")

    indicator_labels = {
        "unauthorised_decision_rate": "Unauthorised Decision Rate",
        "privilege_escalation_incidents": "Privilege Escalation Incidents",
        "human_intervention_weakness": "Human Intervention Weakness",
        "unapproved_high_risk_decisions": "Unapproved High-Risk Decisions",
        "inadequately_explained_decisions": "Inadequately Explained Decisions",
        "incomplete_audit_trails": "Incomplete Audit Trails",
        "excessive_delegation_depth": "Excessive Delegation Depth",
        "authority_concentration": "Authority Concentration",
        "containment_time_exposure": "Containment Time Exposure",
        "containment_failure_rate": "Containment Failure Rate",
        "unassigned_accountability": "Unassigned Accountability",
        "monitoring_review_deficiencies": "Monitoring Review Deficiencies",
    }

    indicator_rows = []

    for indicator, value in aagei_indicators.items():
        indicator_rows.append({
            "Governance Indicator": indicator_labels.get(
                indicator, indicator
            ),
            "Exposure Value": value
        })

    indicator_df = pd.DataFrame(indicator_rows)

    st.dataframe(
        indicator_df,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # -------------------- BOARD INTERPRETATION --------------------

    st.markdown("#### Board-Level Governance Interpretation")

    if not available_dimensions.empty:

        highest_dimension = available_dimensions.loc[
            available_dimensions["Exposure Score"].idxmax()
        ]

        st.markdown(
            f"**Highest Exposure Dimension:** "
            f"{highest_dimension['Governance Dimension']}"
        )

        st.markdown(
            f"**Exposure Score:** "
            f"{highest_dimension['Exposure Score']:.1f} / 100"
        )

    st.markdown(
        """
        The Board should consider the following questions:

        - Is autonomous decision-making authority proportionate to the
          organisation's approved risk appetite?
        - Can human oversight meaningfully challenge or override
          autonomous decisions?
        - Are delegated authorities and agent-to-agent dependencies
          sufficiently controlled?
        - Can the organisation explain, trace and reconstruct material
          AI-driven decisions?
        - Can autonomous activity be contained when governance controls
          fail?
        - Is accountability clearly assigned to identifiable owners?
        """
    )

    st.info(
        "AAGEI is an experimental governance measurement framework. "
        "Its weights, indicators and exposure thresholds are illustrative "
        "and have not been independently validated. It is not a regulatory "
        "rating, predictive model or production risk assessment."
    )

# -------------------- FOOTER --------------------------------

st.divider()

st.caption(
    "DOOM PROTOCOL | PROJECT 07 | THE GOVERNANCE OF AUTONOMOUS POWER"
)

st.caption(
    "Synthetic-data demonstration. All agents, decisions and incidents "
    "are fictional. Metrics are illustrative and not production risk assessments."
)
