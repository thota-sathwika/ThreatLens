
import json
from pathlib import Path
from collections import Counter

DATASET = Path("dataset/threatlens.jsonl")

# Each item contains a fictional incident and its observed evidence.
scenarios = {
    "phishing": [
        ("An employee receives an unexpected invoice email with an unfamiliar payment link.", ["Unexpected invoice", "Unfamiliar payment link"]),
        ("A message impersonating IT asks an employee to confirm their password.", ["IT impersonation", "Password request"]),
        ("An email claims an account will be closed unless the recipient acts immediately.", ["Urgent account threat", "Unexpected action request"]),
        ("A message asks an employee to open an unexpected attachment to view a document.", ["Unexpected attachment", "Unsolicited message"]),
        ("An unfamiliar sender requests gift card payments while claiming to be a manager.", ["Unfamiliar sender", "Unusual payment request"]),
        ("An email asks a user to scan a QR code to restore access to a company account.", ["Unexpected QR code", "Account access request"]),
        ("A message requests confidential company information from an unverified external address.", ["Confidential information request", "Unverified sender"]),
        ("An unexpected email contains a link to a lookalike company login page.", ["Unexpected login link", "Lookalike domain"]),
        ("A supplier email unexpectedly changes bank payment details and requests an urgent transfer.", ["Unexpected bank detail change", "Urgent payment request"])
    ],
    "account_compromise": [
        ("A user reports login notifications they do not recognise.", ["Unrecognised login notifications"]),
        ("A privileged account has a successful login at an unusual time from an unfamiliar location.", ["Privileged account", "Unusual login time", "Unfamiliar location"]),
        ("An employee reports that their password was changed without their knowledge.", ["Unexpected password change"]),
        ("An account shows repeated failed logins followed by a successful login.", ["Repeated failed logins", "Subsequent successful login"]),
        ("A user reports unexpected multi-factor authentication approval prompts.", ["Unexpected authentication prompts"]),
        ("An account's recovery email was changed without an approved request.", ["Unapproved recovery email change"]),
        ("A dormant account suddenly performs several successful logins.", ["Dormant account activity", "Unexpected successful logins"]),
        ("A user reports that active sessions appeared after they signed out.", ["Unexpected active sessions"])
    ],
    "malware_alert": [
        ("Endpoint protection quarantines a file identified as potentially malicious.", ["Endpoint malware alert", "File quarantined"]),
        ("An antivirus tool reports suspicious behaviour from an unknown application.", ["Antivirus alert", "Unknown application"]),
        ("A workstation displays an alert about a potentially harmful attachment.", ["Security alert", "Suspicious attachment"]),
        ("An endpoint monitoring tool reports an application attempting unusual file changes.", ["Unusual file changes", "Endpoint alert"]),
        ("Security software blocks a download because its reputation is unknown.", ["Blocked download", "Unknown reputation"]),
        ("An endpoint reports unexpected changes to startup settings.", ["Unexpected startup changes"]),
        ("A security tool flags an unknown executable, but execution is not confirmed.", ["Unknown executable", "Execution unconfirmed"])
    ],
    "network_anomaly": [
        ("A server generates an unusual increase in outbound network traffic.", ["Unusual outbound traffic"]),
        ("Network monitoring reports connections to an unfamiliar external destination.", ["Unfamiliar external destination"]),
        ("A firewall records repeated connection attempts to a service that is not normally accessed.", ["Repeated connection attempts", "Unusual service"]),
        ("A workstation sends substantially more data than its normal baseline.", ["Unusual outbound data volume"]),
        ("Network monitoring detects unexpected communication between two internal devices.", ["Unexpected internal communication"]),
        ("A server receives traffic spikes outside its normal operating pattern.", ["Unusual traffic spike"]),
        ("A monitoring system reports repeated DNS requests to an unfamiliar domain.", ["Repeated DNS requests", "Unfamiliar domain"])
    ],
    "data_exposure": [
        ("A confidential spreadsheet is shared with an external recipient without approval.", ["Confidential spreadsheet", "Unapproved external sharing"]),
        ("An employee uploads an internal document to an unapproved public storage service.", ["Internal document", "Unapproved storage service"]),
        ("A cloud storage folder containing business records is accidentally made publicly accessible.", ["Business records", "Public accessibility"]),
        ("An employee reports sending a sensitive attachment to the wrong recipient.", ["Sensitive attachment", "Incorrect recipient"]),
        ("An access review finds that a former contractor still has access to confidential files.", ["Former contractor access", "Confidential files"])
    ],
    "benign": [
        ("An employee signs in using their recognised device and normal office network.", ["Recognised device", "Normal office network"]),
        ("An approved software update generates a routine installation notification.", ["Approved software update", "Routine notification"]),
        ("A scheduled backup transfers its usual amount of data to an approved storage service.", ["Scheduled backup", "Approved storage service"]),
        ("An authorised administrator performs a documented maintenance task.", ["Authorised administrator", "Documented maintenance"]),
        ("A user successfully completes a login using their registered device and expected location.", ["Registered device", "Expected location"])
    ],
    "ambiguous": [
        ("A security alert reports unusual network traffic but provides no destination or traffic details.", ["Unusual traffic alert", "Destination unavailable"]),
        ("A user reports an unexpected account notification but cannot provide its source or time.", ["Unexpected notification", "Source and time unknown"]),
        ("A monitoring tool flags a file as suspicious without providing its identity or analysis.", ["Suspicious file alert", "File details missing"]),
        ("A cloud service reports unusual access, but the user identity and affected files are unknown.", ["Unusual cloud access", "Identity and file details missing"])
    ]
}

severity = {
    "phishing": "high",
    "account_compromise": "high",
    "malware_alert": "medium",
    "network_anomaly": "medium",
    "data_exposure": "high",
    "benign": "low",
    "ambiguous": "medium"
}

actions = {
    "phishing": ["Do not follow the link", "Report the message", "Verify the sender through an independent channel"],
    "account_compromise": ["Review authentication logs", "Verify the account owner", "Revoke suspicious sessions if compromise is confirmed"],
    "malware_alert": ["Preserve alert details", "Follow endpoint investigation procedures", "Check file reputation using approved tools"],
    "network_anomaly": ["Review network logs", "Identify the affected systems", "Escalate verified suspicious activity"],
    "data_exposure": ["Restrict unintended access", "Notify the security team", "Review access and sharing logs"],
    "benign": ["Continue routine monitoring"],
    "ambiguous": ["Collect the missing evidence", "Review relevant logs", "Escalate if suspicious activity is confirmed"]
}

def make_record(category, incident, evidence, number):
    is_benign = category == "benign"
    is_ambiguous = category == "ambiguous"

    return {
        "instruction": "Analyse the cybersecurity incident and provide its category, severity, evidence and defensive recommendations.",
        "input": incident,
        "output": {
            "category": category,
            "severity": severity[category],
            "evidence": evidence,
            "explanation": (
                "The supplied description does not establish a threat."
                if is_benign else
                "Available information is insufficient to confirm a specific threat."
                if is_ambiguous else
                "The observed indicators warrant defensive investigation."
            ),
            "recommended_actions": actions[category],
            "escalation_required": not is_benign,
            "uncertainty_notes": (
                "Only the supplied incident description is available; further verification may change the assessment."
            )
        },
        "source": "synthetic",
        "incident_id": f"TL-GEN-{number:03d}"
    }

# Load existing examples.
with DATASET.open("r", encoding="utf-8") as file:
    records = [json.loads(line) for line in file if line.strip()]
    for i, record in enumerate(records, start=1):
        record.setdefault("source", "synthetic")
        record.setdefault("incident_id", f"TL-BASE-{i:03d}")

existing_ids = {
    r.get("incident_id") for r in records if r.get("incident_id")
}

# Add 45 examples only once.
number = 1
added = 0

for category, items in scenarios.items():
    for incident, evidence in items:
        record_id = f"TL-GEN-{number:03d}"

        if record_id not in existing_ids:
            records.append(
                make_record(category, incident, evidence, number)
            )
            added += 1

        number += 1

with DATASET.open("w", encoding="utf-8") as file:
    for record in records:
        file.write(json.dumps(record, ensure_ascii=False) + "\n")

print("New examples added:", added)
print("Total dataset examples:", len(records))


# DATASET QUALITY CHECK

import json
from collections import Counter

path = "dataset/threatlens.jsonl"

valid = 0
errors = []
categories = Counter()
seen = set()

required = [
    "instruction", "input", "output", "source"
]

with open(path, "r", encoding="utf-8") as f:
    for line_no, line in enumerate(f, 1):
        try:
            record = json.loads(line)

            for key in required:
                if key not in record:
                    raise ValueError(f"Missing {key}")

            output = record["output"]

            for key in [
                "category", "severity", "evidence",
                "explanation", "recommended_actions",
                "escalation_required", "uncertainty_notes"
            ]:
                if key not in output:
                    raise ValueError(f"Missing output.{key}")

            if record["input"] in seen:
                raise ValueError("Duplicate incident")

            seen.add(record["input"])
            categories[output["category"]] += 1
            valid += 1

        except Exception as e:
            errors.append(f"Line {line_no}: {e}")

print("\n===== THREATLENS QUALITY REPORT =====")
print("Total records:", valid + len(errors))
print("Valid records:", valid)
print("Errors:", len(errors))
print("Categories:", dict(categories))

for error in errors:
    print(error)

print("RESULT:", "PASS" if not errors else "NEEDS FIXING")
