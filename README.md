# ThreatLens
### AI-Assisted Cybersecurity Incident Analysis

ThreatLens is a cybersecurity incident analysis application that combines a rule-based detection engine with a lightweight Multinomial Naive Bayes machine learning model.

It analyzes incident descriptions, identifies potential threat categories, assesses severity, highlights matching indicators, and provides recommended security actions.

## Features

- Hybrid rule-based and machine learning analysis
- Seven incident categories
- Severity assessment: Low, Medium, High
- Threat indicator identification
- Recommended security actions
- Incident history and dashboard visualizations
- Synthetic cybersecurity dataset
- Model evaluation and training scripts

## Supported Categories

1. Phishing
2. Account Compromise
3. Malware Alert
4. Network Anomaly
5. Data Exposure
6. Benign
7. Ambiguous

## Technology Stack

- Python
- Streamlit
- Multinomial Naive Bayes
- Regular expressions
- JSONL dataset

## Project Structure

```text
ThreatLens/
│
├── app/
│   ├── main.py
│   ├── analyzer.py
│   ├── ml_classifier.py
│   └── __init__.py
│
├── dataset/
│   └── threatlens.jsonl
│
├── models/
│   └── threatlens_nb.json
│
├── scripts/
│   ├── train_model.py
│   └── validate_dataset.py
│
├── evaluation/
│   └── results.txt
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd ThreatLens
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
python -m streamlit run app/main.py
```

## Train the Model

```bash
python scripts/train_model.py
```

The trained model is saved to:

```text
models/threatlens_nb.json
```

## Validate the Dataset

```bash
python scripts/validate_dataset.py
```

## Model Evaluation

The current dataset contains 50 synthetic cybersecurity incident records.

Initial leave-one-out cross-validation results:

| Metric | Result |
|---|---:|
| Accuracy | 50.00% |
| Macro F1 | 0.46 |
| Evaluation records | 50 |

These are preliminary results from a small synthetic dataset. They do not represent production-level detection performance.

## Architecture

```text
Incident Description
        |
        v
Streamlit Interface
        |
        v
Hybrid Analysis Engine
        |
        +----------------------+
        |                      |
        v                      v
Rule-Based Detection    Naive Bayes Model
        |                      |
        +----------+-----------+
                   |
                   v
          Final Assessment
                   |
          +--------+--------+
          |        |        |
          v        v        v
       Category Severity Evidence
                   |
                   v
         Recommended Actions
                   |
                   v
           Dashboard Output
```

## Responsible Use

ThreatLens provides preliminary cybersecurity assessments for educational and demonstration purposes.

Its results are not confirmed security diagnoses. Security findings should be verified by qualified security professionals before taking operational action.

## Project Status

Developed as a cybersecurity and machine learning project.

