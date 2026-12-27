import pandas as pd


def create_treatment_plan(risk_register):

    treatment_data = []

    for _, risk in risk_register.iterrows():

        level = risk["Risk Level"]
        description = risk["Risk"]

        if level == "High":
            action = "Immediate risk mitigation required"
            priority = "Critical"
            owner = "Security Team"

        elif level == "Medium":
            action = "Implement additional security controls"
            priority = "Medium"
            owner = "IT Security Team"

        else:
            action = "Continue monitoring"
            priority = "Low"
            owner = "IT Operations Team"

        treatment_data.append({
            "Risk ID": risk["Risk ID"],
            "Risk": description,
            "Risk Level": level,
            "Treatment Action": action,
            "Priority": priority,
            "Responsible Team": owner,
            "Treatment Status": "Pending"
        })

    return pd.DataFrame(treatment_data)