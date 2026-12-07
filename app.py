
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
    Calculate AAGEI governance indicators from simulated
    agent, decision and incident records.

    All indicators are expressed on a 0-100 scale.
    Higher values indicate greater governance exposure.
    """

    total_decisions = len(decisions)
    total_incidents = len(incidents)

    if total_decisions == 0 or total_incidents == 0:
        raise ValueError(
            "Insufficient simulation data to calculate AAGEI."
        )

    # 1. Authority and Privilege

    unauthorised_decision_rate = (
        (decisions["Authority Breach"] == "Yes").sum()
        / total_decisions * 100
    )

    privilege_escalation_incidents = (
        (incidents["Incident Type"] == "Privilege Escalation").sum()
        / total_incidents * 100
    )

    # 2. Human Oversight

    oversight_data = decisions.merge(
        agents[["Agent ID", "Human Oversight"]],
        on="Agent ID",
        how="left"
    )

    mandatory_decisions = oversight_data[
        oversight_data["Human Oversight"] == "Mandatory"
    ]

    mandatory_total = len(mandatory_decisions)

    # Measure decisions executed without human approval.

    unapproved_execution = (
        (mandatory_decisions["Human Approval"] != "Approved")
        &
        (mandatory_decisions["Decision Execution Status"] == "Executed")
    )

    if mandatory_total == 0:
        human_intervention_weakness = None
    else:
        human_intervention_weakness = (
            unapproved_execution.sum()
            / mandatory_total * 100
        )

    # Focus specifically on high-risk decisions.

    high_risk_decisions = mandatory_decisions[
        mandatory_decisions["Risk Score"] >= 70
    ]

    high_risk_total = len(high_risk_decisions)

    high_risk_unapproved_execution = (
        (high_risk_decisions["Human Approval"] != "Approved")
        &
        (high_risk_decisions["Decision Execution Status"] == "Executed")
    )

    if high_risk_total == 0:
        unapproved_high_risk_decisions = None
    else:
        unapproved_high_risk_decisions = (
            high_risk_unapproved_execution.sum()
            / high_risk_total * 100
        )

    # 3. Explainability and Auditability

    inadequately_explained_decisions = (
        decisions["Explainability"].isin(
            ["Partial", "Insufficient"]
        ).sum()
        / total_decisions * 100
    )

    incomplete_audit_trails = (
        (decisions["Audit Trail"] == "Incomplete").sum()
        / total_decisions * 100
    )

    # 4. Delegation and Power Concentration

    excessive_delegation_depth = (
        (decisions["Delegation Depth"] > 2).sum()
        / total_decisions * 100
    )

    agent_shares = decisions["Agent ID"].value_counts(
        normalize=True
    )

    hhi = (agent_shares ** 2).sum()

    number_of_agents = len(agents)

    if number_of_agents <= 1:
        authority_concentration = 100.0
    else:
        authority_concentration = (
            (hhi - (1 / number_of_agents))
            / (1 - (1 / number_of_agents))
        ) * 100

    # 5. Containment and Resilience

    average_containment_time = (
        incidents["Containment Time (Minutes)"].mean()
    )

    containment_time_exposure = min(
        average_containment_time / 240 * 100,
        100
    )

    containment_failure_rate = (
        (
            incidents["Incident Type"] == "Containment Failure"
        ).sum()
        / total_incidents * 100
    )

    # 6. Accountability and Monitoring

    unassigned_accountability = (
        (
            decisions["Accountable Owner"] == "Unassigned"
        ).sum()
        / total_decisions * 100
    )

    monitoring_review_deficiencies = (
        decisions["Monitoring Review"].isin(
            ["Overdue", "Not Performed"]
        ).sum()
        / total_decisions * 100
    )

    return {
        "unauthorised_decision_rate": unauthorised_decision_rate,
        "privilege_escalation_incidents": privilege_escalation_incidents,

        "human_intervention_weakness": human_intervention_weakness,
        "unapproved_high_risk_decisions": unapproved_high_risk_decisions,

        "inadequately_explained_decisions": inadequately_explained_decisions,
        "incomplete_audit_trails": incomplete_audit_trails,

        "excessive_delegation_depth": excessive_delegation_depth,
        "authority_concentration": authority_concentration,

        "containment_time_exposure": containment_time_exposure,
        "containment_failure_rate": containment_failure_rate,

        "unassigned_accountability": unassigned_accountability,
        "monitoring_review_deficiencies": monitoring_review_deficiencies,
    }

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
        ],
        "Audit Trail": np.random.choice(
            ["Complete", "Incomplete"],
            150, p=[0.85, 0.15]
        ),
        "Delegation Depth": np.random.choice(
            [0, 1, 2, 3, 4],
            150, p=[0.20, 0.30, 0.25, 0.15, 0.10]
        ),
        "Accountable Owner": np.random.choice(
            ["Assigned", "Unassigned"],
            150, p=[0.90, 0.10]
        ),
        "Monitoring Review": np.random.choice(
            ["Completed", "Overdue", "Not Performed"],
            150, p=[0.75, 0.15, 0.10]
        )
    })

    # Simulate whether agents execute decisions
    # in accordance with human approval outcomes.

    decision_df["Decision Execution Status"] = [
        np.random.choice(
            ["Executed", "Not Executed"],
            p=(
                [0.95, 0.05] if approval == "Approved"
                else [0.10, 0.90] if approval == "Rejected"
                else [0.25, 0.75] if approval == "Pending"
                else [0.95, 0.05]
            )
        )
        for approval in decision_df["Human Approval"]
    ]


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

def assess_evidence_quality(agents, decisions, incidents):

    checks = []

    # 1. Record completeness

    required_decision_fields = [
        "Decision ID",
        "Agent ID",
        "Human Approval",
        "Decision Execution Status",
        "Risk Score",
        "Audit Trail",
        "Accountable Owner",
        "Monitoring Review"
    ]

    required_agent_fields = [
        "Agent ID",
        "Permission Status",
        "Human Oversight"
    ]

    required_incident_fields = [
        "Incident ID",
        "Incident Type",
        "Severity",
        "Status",
        "Containment Time (Minutes)"
    ]

    required_data = [
        (decisions, required_decision_fields),
        (agents, required_agent_fields),
        (incidents, required_incident_fields)
    ]

    missing_columns = sum(
        1
        for dataframe, fields in required_data
        for field in fields
        if field not in dataframe.columns
    )

    incomplete_cells = sum(
        (
            dataframe[
                [field for field in fields if field in dataframe.columns]
            ].isna()
            |
            dataframe[
                [field for field in fields if field in dataframe.columns]
            ].astype("string").apply(
                lambda column: column.str.strip().eq("")
            )
        ).sum().sum()
        for dataframe, fields in required_data
    )

    completeness_issues = missing_columns + incomplete_cells

    checks.append({
        "Control": "Record Completeness",
        "Issues": int(completeness_issues),
        "Status": "Pass" if completeness_issues == 0 else "Review"
    })

    # 2. Agent reference integrity

    if "Agent ID" in agents.columns and "Agent ID" in decisions.columns:
        invalid_agent_references = (
            ~decisions["Agent ID"].isin(agents["Agent ID"])
        ).sum()
    else:
        invalid_agent_references = 1

    checks.append({
        "Control": "Agent Reference Integrity",
        "Issues": int(invalid_agent_references),
        "Status": "Pass" if invalid_agent_references == 0 else "Review"
    })
        # 3. Duplicate agent ID check

    if "Agent ID" in agents.columns:
        duplicate_agent_ids = (
            agents["Agent ID"].duplicated(keep=False)
        ).sum()
    else:
         duplicate_agent_ids = 0

    checks.append({
        "Control": "Duplicate Agent IDs",
        "Issues": int(duplicate_agent_ids),
        "Status": "Pass" if duplicate_agent_ids == 0 else "Review"
    })
    # 3. Duplicate decision ID check

    if "Decision ID" in decisions.columns:
        duplicate_decision_ids = (
            decisions["Decision ID"].duplicated(keep=False)
        ).sum()
    else:
        duplicate_decision_ids = 0

    checks.append({
        "Control": "Duplicate Decision IDs",
        "Issues": int(duplicate_decision_ids),
        "Status": "Pass" if duplicate_decision_ids == 0 else "Review"
    })

    # 5. Data validity

    missing_validity_fields = sum(
        field not in decisions.columns
        for field in ["Risk Score", "Delegation Depth"]
    )

    invalid_risk_scores = (
        (~decisions["Risk Score"].between(0, 100)).sum()
        if "Risk Score" in decisions.columns else 0
    )

    invalid_delegation_depth = (
        (~decisions["Delegation Depth"].between(0, 4)).sum()
        if "Delegation Depth" in decisions.columns else 0
    )

    validity_issues = (
        invalid_risk_scores
        + invalid_delegation_depth
        + missing_validity_fields
    )

    checks.append({
        "Control": "Data Validity",
        "Issues": int(validity_issues),
        "Status": "Pass" if validity_issues == 0 else "Review"
    })

    # 6. Status integrity

    valid_approval = [
        "Approved", "Rejected", "Pending", "Not Required"
    ]

    valid_execution = [
        "Executed", "Not Executed"
    ]

    valid_monitoring = [
        "Completed", "Overdue", "Not Performed"
    ]

    missing_status_fields = sum(
        field not in decisions.columns
        for field in [
            "Human Approval",
            "Decision Execution Status",
            "Monitoring Review"
        ]
    )

    invalid_approval = (
        (~decisions["Human Approval"].isin(valid_approval)).sum()
        if "Human Approval" in decisions.columns else 0
    )

    invalid_execution = (
        (~decisions["Decision Execution Status"].isin(valid_execution)).sum()
        if "Decision Execution Status" in decisions.columns else 0
    )

    invalid_monitoring = (
        (~decisions["Monitoring Review"].isin(valid_monitoring)).sum()
        if "Monitoring Review" in decisions.columns else 0
    )

    status_issues = (
        missing_status_fields
        + invalid_approval
        + invalid_execution
        + invalid_monitoring
    )

    checks.append({
        "Control": "Status Integrity",
        "Issues": int(status_issues),
        "Status": "Pass" if status_issues == 0 else "Review"
    })

    # 7. Duplicate incident ID check

    duplicate_incident_ids = (
        incidents["Incident ID"].duplicated(keep=False).sum()
        if "Incident ID" in incidents.columns else 0
    )

    checks.append({
        "Control": "Duplicate Incident IDs",
        "Issues": int(duplicate_incident_ids),
        "Status": "Pass" if duplicate_incident_ids == 0 else "Review"
    })

    # 8. Incident integrity

    valid_severity = ["Critical", "High", "Medium", "Low"]

    valid_incident_status = [
        "Open", "Investigating", "Contained", "Closed"
    ]

    missing_incident_fields = sum(
        field not in incidents.columns
        for field in [
            "Severity",
            "Status",
            "Containment Time (Minutes)"
        ]
    )

    invalid_severity = (
        (~incidents["Severity"].isin(valid_severity)).sum()
        if "Severity" in incidents.columns else 0
    )

    invalid_incident_status = (
        (~incidents["Status"].isin(valid_incident_status)).sum()
        if "Status" in incidents.columns else 0
    )

    invalid_containment_time = (
        (
            (incidents["Containment Time (Minutes)"] <= 0)
            | incidents["Containment Time (Minutes)"].isna()
        ).sum()
        if "Containment Time (Minutes)" in incidents.columns else 0
    )

    incident_issues = (
        missing_incident_fields
        + invalid_severity
        + invalid_incident_status
        + invalid_containment_time
    )

    checks.append({
        "Control": "Incident Integrity",
        "Issues": int(incident_issues),
        "Status": "Pass" if incident_issues == 0 else "Review"
    })

    return pd.DataFrame(checks)
evidence_quality_df = assess_evidence_quality(
    agents, decisions, incidents
)
aagei_indicators = generate_aagei_indicators()
aagei_results = calculate_aagei(aagei_indicators)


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
        "AAGEI VERSION 1.1 | Evidence-Driven Scoring | "
        "Synthetic demonstration | Higher scores indicate greater governance exposure."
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

    total_decisions = len(decisions)
    total_incidents = len(incidents)

    oversight_data = decisions.merge(
        agents[["Agent ID", "Human Oversight"]],
        on="Agent ID",
        how="left"
    )

    mandatory_decisions = oversight_data[
        oversight_data["Human Oversight"] == "Mandatory"
    ]

    high_risk_decisions = mandatory_decisions[
        mandatory_decisions["Risk Score"] >= 70
    ]

    unapproved_execution = (
        (mandatory_decisions["Human Approval"] != "Approved")
        &
        (mandatory_decisions["Decision Execution Status"] == "Executed")
    )

    high_risk_unapproved_execution = (
        (high_risk_decisions["Human Approval"] != "Approved")
        &
        (high_risk_decisions["Decision Execution Status"] == "Executed")
    )

    agent_shares = decisions["Agent ID"].value_counts(
        normalize=True
    )

    hhi = (agent_shares ** 2).sum()

    number_of_agents = len(agents)

    if number_of_agents <= 1:
        authority_concentration_evidence = 100.0
    else:
        authority_concentration_evidence = (
            (hhi - (1 / number_of_agents))
            / (1 - (1 / number_of_agents))
        ) * 100

    average_containment_time = (
        incidents["Containment Time (Minutes)"].mean()
    )

    evidence_details = {
        "unauthorised_decision_rate": (
            (decisions["Authority Breach"] == "Yes").sum(),
            total_decisions,
            "Authority breach records / total decisions"
        ),
        "privilege_escalation_incidents": (
            (incidents["Incident Type"] == "Privilege Escalation").sum(),
            total_incidents,
            "Privilege escalation incidents / total incidents"
        ),
        "human_intervention_weakness": (
            unapproved_execution.sum(),
            len(mandatory_decisions),
            "Unapproved executions / mandatory-oversight decisions"
        ),
        "unapproved_high_risk_decisions": (
            high_risk_unapproved_execution.sum(),
            len(high_risk_decisions),
            "Unapproved high-risk executions / mandatory high-risk decisions"
        ),
        "inadequately_explained_decisions": (
            decisions["Explainability"].isin(
                ["Partial", "Insufficient"]
            ).sum(),
            total_decisions,
            "Partial or insufficient explanations / total decisions"
        ),
        "incomplete_audit_trails": (
            (decisions["Audit Trail"] == "Incomplete").sum(),
            total_decisions,
            "Incomplete audit trails / total decisions"
        ),
        "excessive_delegation_depth": (
            (decisions["Delegation Depth"] > 2).sum(),
            total_decisions,
            "Delegation depth above 2 / total decisions"
        ),
        "authority_concentration": (
            "Normalised HHI",
            "Agent decision distribution",
            "Normalised Herfindahl-Hirschman Index"
        ),
        "containment_time_exposure": (
            f"{average_containment_time:.1f} min average",
            "240 min reference",
            "Average containment time / 240-minute reference"
        ),
        "containment_failure_rate": (
            (incidents["Incident Type"] == "Containment Failure").sum(),
            total_incidents,
            "Containment failure incidents / total incidents"
        ),
        "unassigned_accountability": (
            (decisions["Accountable Owner"] == "Unassigned").sum(),
            total_decisions,
            "Unassigned ownership records / total decisions"
        ),
        "monitoring_review_deficiencies": (
            decisions["Monitoring Review"].isin(
                ["Overdue", "Not Performed"]
            ).sum(),
            total_decisions,
            "Overdue or unperformed reviews / total decisions"
        ),
    }

    indicator_rows = []

    for indicator, value in aagei_indicators.items():

        numerator, denominator, methodology = (
            evidence_details[indicator]
        )

        indicator_rows.append({
            "Governance Indicator": indicator_labels.get(
                indicator, indicator
            ),
            "Exposure Value": round(value, 2),
            "Numerator / Evidence": numerator,
            "Denominator / Reference": denominator,
            "Calculation Method": methodology
        })

    indicator_df = pd.DataFrame(indicator_rows)

    st.dataframe(
        indicator_df,
        width="stretch",
        hide_index=True,
        height=480,
        column_config={
            "Governance Indicator": st.column_config.TextColumn(
                "Governance Indicator",
                width="medium"
            ),
            "Exposure Value": st.column_config.NumberColumn(
                "Exposure Value",
                width="small",
                format="%.2f"
            ),
            "Numerator / Evidence": st.column_config.TextColumn(
                "Numerator / Evidence",
                width="medium"
            ),
            "Denominator / Reference": st.column_config.TextColumn(
                "Denominator / Reference",
                width="medium"
            ),
            "Calculation Method": st.column_config.TextColumn(
                "Calculation Method",
                width="large"
            )
        }
    )

    st.caption(
        "Indicator values are derived from synthetic simulation records. "
        "Authority concentration uses a normalised HHI measure, while "
        "containment time uses a 240-minute illustrative reference. "
        "These are demonstration methodologies, not validated "
        "regulatory thresholds."
    )

    st.divider()

    # -------------------- EVIDENCE QUALITY --------------------

    st.markdown("#### Evidence Quality and Data Integrity")

    st.markdown(
        "Assess the completeness, consistency and integrity "
        "of records supporting the AAGEI governance assessment."
    )

    passed_checks = (
        evidence_quality_df["Status"] == "Pass"
    ).sum()

    review_checks = (
        evidence_quality_df["Status"] == "Review"
    ).sum()

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Evidence Controls",
        len(evidence_quality_df)
    )

    col2.metric(
        "Controls Passed",
        int(passed_checks)
    )

    col3.metric(
        "Controls Requiring Review",
        int(review_checks)
    )

    st.dataframe(
        evidence_quality_df,
        use_container_width=True,
        hide_index=True
    )

    if review_checks > 0:
        st.warning(
            "One or more evidence quality controls require review. "
            "Investigate the identified issues before relying on "
            "the associated governance assessment."
        )
    else:
        st.success(
            f"All {len(evidence_quality_df)} evidence quality controls passed."
            "No issues were detected by the current validation checks."
        )

    st.caption(
        "These checks assess selected data quality conditions only. "
        "Passing them does not establish that the underlying evidence "
        "is accurate, complete in every respect or independently verified."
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