import pandas as pd


def get_audit_findings():

    findings = [
        {
            "Finding ID": "AUD001",
            "Finding": "No regular access review",
            "Severity": "High",
            "Department": "IT",
            "Status": "Open",
            "Remediation": "Conduct periodic user access reviews"
        },
        {
            "Finding ID": "AUD002",
            "Finding": "Security awareness training incomplete",
            "Severity": "Medium",
            "Department": "HR",
            "Status": "In Progress",
            "Remediation": "Complete employee security training"
        },
        {
            "Finding ID": "AUD003",
            "Finding": "Backup testing not documented",
            "Severity": "Low",
            "Department": "IT Operations",
            "Status": "Open",
            "Remediation": "Document and test backup procedures"
        }
    ]

    return pd.DataFrame(findings)