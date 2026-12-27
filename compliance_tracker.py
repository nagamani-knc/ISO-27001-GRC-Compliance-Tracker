import pandas as pd


def get_compliance_controls():

    controls = [
        {
            "Control ID": "A.5.15",
            "Control Name": "Access Control",
            "Purpose": "Manage access to information",
            "Status": "Implemented"
        },
        {
            "Control ID": "A.5.24",
            "Control Name": "Incident Management Planning",
            "Purpose": "Prepare for security incidents",
            "Status": "In Progress"
        },
        {
            "Control ID": "A.6.3",
            "Control Name": "Information Security Awareness",
            "Purpose": "Train employees on security",
            "Status": "Pending"
        },
        {
            "Control ID": "A.8.13",
            "Control Name": "Information Backup",
            "Purpose": "Protect important business data",
            "Status": "Implemented"
        },
        {
            "Control ID": "A.8.15",
            "Control Name": "Logging",
            "Purpose": "Record important system activities",
            "Status": "In Progress"
        }
    ]

    return pd.DataFrame(controls)