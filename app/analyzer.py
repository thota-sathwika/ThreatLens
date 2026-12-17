import re

from app.ml_classifier import predict_incident


THREAT_RULES = {
    "phishing": [
        "phishing", "suspicious link", "unfamiliar link",
        "password reset", "urgent password reset",
        "verify your account", "unfamiliar website",
        "click the link", "clicking the link",
        "bank password", "it department",
        "entered their credentials", "entered credentials"
    ],
    "malware_alert": [
        "malware", "ransomware", "trojan", "virus",
        "malicious file", "infected file",
        "suspicious attachment", "malicious attachment"
    ],
    "account_compromise": [
        "unauthorized login", "unauthorized access",
        "account hacked", "unknown login",
        "unfamiliar login", "stolen credentials",
        "suspicious login", "password stolen",
        "unfamiliar ip", "unknown ip",
        "unfamiliar ip address", "unknown ip address",
        "multiple login attempts", "entered their credentials",
        "account compromised"
    ],
    "data_exposure": [
        "data leak", "exposed data", "sensitive information",
        "customer records", "publicly accessible",
        "data breach", "database exposed",
        "confidential information"
    ],
    "network_anomaly": [
        "unusual network traffic", "unknown ip",
        "port scanning", "network anomaly",
        "unusual traffic", "multiple connections",
        "suspicious network activity"
    ]
}


SEVERITY_RULES = {
    "high": [
        "ransomware", "data breach", "stolen credentials",
        "unauthorized access", "customer records",
        "account hacked", "unknown login",
        "unfamiliar login", "unfamiliar ip address",
        "multiple login attempts", "account compromised"
    ],
    "medium": [
        "failed login", "suspicious login",
        "unknown ip", "unusual traffic",
        "suspicious link", "unfamiliar link",
        "unfamiliar website", "bank password",
        "password reset", "verify your account"
    ]
}


RECOMMENDATIONS = {
    "phishing": [
        "Do not click suspicious links or download unexpected attachments.",
        "Verify the sender through an official communication channel.",
        "Report the suspicious email to your security team.",
        "If credentials were entered, change the password immediately."
    ],
    "malware_alert": [
        "Isolate the affected device from the network.",
        "Run an approved security scan.",
        "Avoid opening suspicious files.",
        "Contact your security team."
    ],
    "account_compromise": [
        "Change the affected password using a trusted device.",
        "Enable multi-factor authentication.",
        "Terminate suspicious active sessions.",
        "Review recent login activity and IP addresses.",
        "Contact your security team immediately."
    ],
    "data_exposure": [
        "Restrict access to exposed information.",
        "Preserve relevant logs and evidence.",
        "Identify the affected systems and records.",
        "Notify the responsible security team."
    ],
    "network_anomaly": [
        "Investigate unusual network activity.",
        "Review firewall and network logs.",
        "Identify suspicious IP addresses.",
        "Escalate confirmed suspicious activity."
    ],
    "benign": [
        "No immediate action is indicated by the available information.",
        "Continue routine security monitoring."
    ],
    "ambiguous": [
        "Collect additional logs and evidence.",
        "Verify the source and potential impact.",
        "Escalate if suspicious activity is confirmed."
    ]
}


def analyze_incident(description):
    """Combine ML prediction and transparent rule-based assessment."""

    if not isinstance(description, str) or not description.strip():
        raise ValueError("Please enter an incident description.")

    text = re.sub(r"\s+", " ", description.lower()).strip()

    scores = {
        category: sum(1 for keyword in keywords if keyword in text)
        for category, keywords in THREAT_RULES.items()
    }

    account_signals = [
        "unknown login",
        "unfamiliar login",
        "unfamiliar ip address",
        "multiple login attempts",
        "account compromised"
    ]

    confirmed_access_signals = sum(
        1 for signal in account_signals if signal in text
    )

    best_category = max(scores, key=scores.get)

    if confirmed_access_signals >= 2:
        rule_category = "account_compromise"
    elif scores[best_category] > 0:
        rule_category = best_category
    else:
        rule_category = None

    # ML prediction is supporting evidence, not a confirmed diagnosis.
    try:
        ml_result = predict_incident(description)
        ml_category = (
            ml_result.get("category")
            if isinstance(ml_result, dict)
            else ml_result
        )
        if ml_category not in RECOMMENDATIONS:
            ml_category = "ambiguous"
        ml_available = True
    except Exception:
        ml_category = "ambiguous"
        ml_available = False

    # Clear rule-based indicators take priority over the ML prediction.
    if rule_category:
        category = rule_category
    elif ml_available:
        category = ml_category
    else:
        category = "ambiguous"

    if category == "benign" and rule_category:
        category = rule_category

    evidence = [
        keyword
        for keyword in THREAT_RULES.get(category, [])
        if keyword in text
    ]

    high_severity = any(
        keyword in text for keyword in SEVERITY_RULES["high"]
    )

    medium_severity = any(
        keyword in text for keyword in SEVERITY_RULES["medium"]
    )

    if category == "ambiguous":
        severity = "medium"
    elif high_severity:
        severity = "high"
    elif medium_severity:
        severity = "medium"
    else:
        severity = "low"

    if category == "account_compromise" and confirmed_access_signals >= 2:
        severity = "high"

    explanation = (
        f"ThreatLens identified {len(evidence)} matching indicator(s): "
        f"{', '.join(evidence)}. "
        f"These indicators are associated with "
        f"{category.replace('_', ' ')}."
        if evidence
        else (
            f"ML prediction suggests {category.replace('_', ' ')}. "
            "No matching rule-based indicators were found. "
            "Additional verification is required."
            if ml_available and category != "ambiguous"
            else "No recognized threat indicators were found. "
                 "Additional information is required."
        )
    )

    uncertainty = (
        "Hybrid preliminary assessment using machine learning and "
        "rule-based indicators. Findings require security analyst "
        "verification. The ML model was unavailable."
        if not ml_available
        else
        "Hybrid preliminary assessment using machine learning and "
        "rule-based indicators. The ML model has limited evaluation "
        "performance on a small synthetic dataset. Findings require "
        "security analyst verification."
    )

    return {
        "category": category,
        "severity": severity,
        "evidence": evidence,
        "explanation": explanation,
        "recommended_actions": RECOMMENDATIONS[category],
        "escalation_required": severity == "high",
        "uncertainty_notes": uncertainty
    }
