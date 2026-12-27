from audit_tracker import get_audit_findings
from compliance_tracker import get_compliance_controls
from risk_treatment import create_treatment_plan
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="ISO 27001 GRC Tracker",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ ISO 27001 – GRC Risk & Compliance Tracker")
st.write("Governance, Risk Management and Compliance Dashboard")


# Risk Classification
def classify_risk(score):
    if score >= 15:
        return "High"
    elif score >= 8:
        return "Medium"
    return "Low"


# Initial Risk Register
if "risk_register" not in st.session_state:
    risk_data = [
        {
            "Risk ID": "R001",
            "Asset": "Employee Laptop",
            "Risk": "Unauthorized Access",
            "Likelihood": 4,
            "Impact": 5,
            "Control": "Access Control",
            "Status": "Open"
        },
        {
            "Risk ID": "R002",
            "Asset": "Company Database",
            "Risk": "Data Breach",
            "Likelihood": 3,
            "Impact": 5,
            "Control": "Data Protection",
            "Status": "In Progress"
        },
        {
            "Risk ID": "R003",
            "Asset": "Email Server",
            "Risk": "Phishing Attack",
            "Likelihood": 4,
            "Impact": 3,
            "Control": "Security Awareness",
            "Status": "Open"
        }
    ]

    initial_df = pd.DataFrame(risk_data)
    initial_df["Risk Score"] = (
        initial_df["Likelihood"] * initial_df["Impact"]
    )
    initial_df["Risk Level"] = initial_df["Risk Score"].apply(
        classify_risk
    )

    st.session_state["risk_register"] = initial_df


# Add New Security Risk
st.subheader("➕ Add New Security Risk")

with st.form("risk_form"):
    asset = st.text_input("Asset Name")
    risk = st.text_input("Risk Description")

    likelihood = st.slider(
        "Likelihood",
        min_value=1,
        max_value=5,
        value=3
    )

    impact = st.slider(
        "Impact",
        min_value=1,
        max_value=5,
        value=3
    )

    control = st.text_input("Existing Security Control")

    submitted = st.form_submit_button("Add Risk")

    if submitted:
        if asset.strip() and risk.strip():
            score = likelihood * impact
            level = classify_risk(score)

            new_risk = {
                "Risk ID": f"R{len(st.session_state['risk_register']) + 1:03d}",
                "Asset": asset,
                "Risk": risk,
                "Likelihood": likelihood,
                "Impact": impact,
                "Control": control,
                "Status": "Open",
                "Risk Score": score,
                "Risk Level": level
            }

            st.session_state["risk_register"] = pd.concat(
                [
                    st.session_state["risk_register"],
                    pd.DataFrame([new_risk])
                ],
                ignore_index=True
            )

            st.success("New risk added successfully!")
        else:
            st.error(
                "Please enter both Asset Name and Risk Description."
            )


# Get Updated Risk Register
df = st.session_state["risk_register"]


# Dashboard Metrics
st.divider()
st.subheader("📊 Risk Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Risks", len(df))

with col2:
    high_risks = len(df[df["Risk Level"] == "High"])
    st.metric("High Risks", high_risks)

with col3:
    open_risks = len(df[df["Status"] == "Open"])
    st.metric("Open Risks", open_risks)


# Risk Register
st.divider()
st.subheader("📋 Information Security Risk Register")

st.dataframe(df, use_container_width=True)


# Risk Analysis Chart
st.subheader("📈 Risk Level Analysis")

risk_counts = (
    df["Risk Level"]
    .value_counts()
    .reindex(["High", "Medium", "Low"], fill_value=0)
    .rename_axis("Risk Level")
    .reset_index(name="Count")
)

st.bar_chart(
    risk_counts,
    x="Risk Level",
    y="Count"
)


# ISO 27001 Compliance Tracker
st.divider()
st.subheader("📑 ISO 27001 Control Compliance")

compliance_df = get_compliance_controls()

st.dataframe(
    compliance_df,
    use_container_width=True
)

# Compliance Summary
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Controls",
        len(compliance_df)
    )

with col2:
    st.metric(
        "Implemented",
        len(compliance_df[
            compliance_df["Status"] == "Implemented"
        ])
    )

with col3:
    st.metric(
        "Pending",
        len(compliance_df[
            compliance_df["Status"] == "Pending"
        ])
    )






# Risk Treatment Recommendations
st.divider()
st.subheader("🛠️ Risk Treatment Recommendations")

for _, row in df.iterrows():
    if row["Risk Level"] == "High":
        st.error(
            f"{row['Risk ID']}: {row['Risk']} – "
            "Prioritize risk treatment."
        )

    elif row["Risk Level"] == "Medium":
        st.warning(
            f"{row['Risk ID']}: {row['Risk']} – "
            "Review and apply suitable controls."
        )

    else:
        st.info(
            f"{row['Risk ID']}: {row['Risk']} – "
            "Continue monitoring."
        )


# Export Risk Register
st.divider()
st.subheader("📥 Export Risk Register")

csv_data = df.to_csv(index=False)

st.download_button(
    label="Download Risk Register (CSV)",
    data=csv_data,
    file_name="GRC_Risk_Register.csv",
    mime="text/csv"
)

st.success("GRC Risk Assessment Dashboard is ready.")
# Risk Treatment Plan
st.divider()
st.subheader("📝 Risk Treatment Plan")

treatment_df = create_treatment_plan(df)

st.dataframe(
    treatment_df,
    use_container_width=True
)

# Download Treatment Plan
treatment_csv = treatment_df.to_csv(index=False)

st.download_button(
    label="📥 Download Risk Treatment Plan",
    data=treatment_csv,
    file_name="GRC_Risk_Treatment_Plan.csv",
    mime="text/csv"
)
# Audit Findings and Remediation Tracker
st.divider()
st.subheader("🔍 Audit Findings & Remediation Tracker")

audit_df = get_audit_findings()

st.dataframe(
    audit_df,
    use_container_width=True
)

# Audit Summary
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Findings", len(audit_df))

with col2:
    st.metric(
        "Open Findings",
        len(audit_df[audit_df["Status"] == "Open"])
    )

with col3:
    st.metric(
        "High Severity",
        len(audit_df[audit_df["Severity"] == "High"])
    )

# Download Audit Report
audit_csv = audit_df.to_csv(index=False)

st.download_button(
    label="📥 Download Audit Findings Report",
    data=audit_csv,
    file_name="GRC_Audit_Findings.csv",
    mime="text/csv"
)