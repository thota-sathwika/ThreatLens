# ◈ ThreatLens

**AI-Assisted Cybersecurity Incident Analysis**

ThreatLens is a cybersecurity incident analysis application designed to help users identify, classify, and assess potential security threats through a combination of machine learning and rule-based detection.

Users can submit incident descriptions and receive a preliminary assessment containing the predicted threat category, severity level, supporting indicators, explanation, and recommended actions.

The application combines a custom Multinomial Naive Bayes classifier with rule-based threat indicators and presents the results through an interactive Streamlit dashboard.

## Problem and Solution

Cybersecurity incidents can appear in different forms, including suspicious emails, unauthorized account activity, malware alerts, unusual network traffic, and accidental data exposure.

Identifying these incidents manually can be time-consuming, especially when security teams need to review multiple reports and understand the indicators associated with each incident.

ThreatLens addresses this challenge by providing a centralized incident-analysis interface.

It analyzes submitted incident descriptions using machine-learning predictions and rule-based indicators, then presents a structured assessment to help users understand potential security concerns and determine appropriate next steps.

ThreatLens is designed as a preliminary analysis and awareness tool, not as a replacement for professional security investigation.

## Features

- **Incident Analysis:** Submit cybersecurity incident descriptions for assessment.
- **Hybrid Detection:** Combines machine learning and rule-based threat detection.
- **Seven Threat Categories:** Classifies incidents across seven predefined categories.
- **Severity Assessment:** Provides preliminary severity levels.
- **Evidence Identification:** Highlights matching indicators found in incident descriptions.
- **Explainable Results:** Provides explanations for the generated assessment.
- **Recommended Actions:** Suggests security actions based on the detected category.
- **Incident History:** Maintains analysis history within the application session.
- **Dashboard Analytics:** Displays incident statistics and category distributions.
- **Machine Learning Model:** Uses a custom Multinomial Naive Bayes classifier.
- **Dataset Validation:** Includes a script to validate dataset structure and records.
- **Model Evaluation:** Includes leave-one-out cross-validation and category-level metrics.

## Threat Categories

ThreatLens currently supports seven categories:

| Category | Description |
|---|---|
| Phishing | Suspicious messages, deceptive links, and credential-harvesting attempts. |
| Account Compromise | Potential unauthorized access or suspicious account activity. |
| Malware Alert | Indicators associated with malicious software or infected systems. |
| Network Anomaly | Unusual network activity or unexpected communication patterns. |
| Data Exposure | Potential unauthorized disclosure or exposure of sensitive information. |
| Benign | Activities that do not show clear indicators of a security threat. |
| Ambiguous | Incidents that require additional information or manual investigation. |

## How ThreatLens Works

ThreatLens follows a hybrid incident-analysis approach.

When a user submits an incident description:

1. The application receives the incident text.
2. The rule-based engine searches for predefined threat indicators.
3. The machine-learning classifier predicts a category when rule-based indicators are insufficient.
4. The analyzer determines a preliminary severity level.
5. Matching indicators are collected as supporting evidence.
6. An explanation and recommended actions are generated.
7. The results are displayed in the Streamlit dashboard.

The hybrid approach combines predefined security indicators with machine-learning classification to provide a structured preliminary assessment.

## Architecture

ThreatLens uses a modular Python architecture.

The Streamlit application provides the user interface and communicates with the analyzer module. The analyzer combines rule-based detection with the trained machine-learning classifier. The classifier loads its trained model from a JSON file and uses the cybersecurity dataset during training and evaluation.

### System Architecture

```text
             User
              |
              | Incident Description
              v
      Streamlit Dashboard
          (app/main.py)
              |
              v
       Incident Analyzer
        (app/analyzer.py)
              |
       +------+------+
       |             |
       v             v
 Rule-Based       ML Classifier
 Detection       (Naive Bayes)
       |             |
       |             v
       |        Trained Model
       |        (JSON File)
       |             |
       +------+------+
              |
              v
      Analysis Results
              |
     +--------+---------+
     |        |         |
     v        v         v
  Category Severity Evidence
     |        |         |
     +--------+---------+
              |
              v
     Recommendations
              |
              v
      Streamlit Dashboard
```

## Machine Learning Approach

ThreatLens uses a custom Multinomial Naive Bayes classifier implemented in Python.

The model analyzes text descriptions and predicts one of the seven supported incident categories.

### Model Workflow

1. Load the cybersecurity dataset.
2. Validate the training records.
3. Tokenize incident descriptions.
4. Calculate category and token probabilities.
5. Train the Multinomial Naive Bayes classifier.
6. Evaluate predictions using leave-one-out cross-validation.
7. Save the trained model as a JSON file.
8. Load the model during incident analysis.

The trained model is stored in:

`models/threatlens_nb.json`

The training implementation is available in:

`app/ml_classifier.py`

The training script is:

`scripts/train_model.py`

## Dataset

ThreatLens includes a structured synthetic cybersecurity incident dataset.

The dataset is stored in JSON Lines format:

`dataset/threatlens.jsonl`

### Dataset Distribution

| Category | Records |
|---|---:|
| Phishing | 10 |
| Account Compromise | 8 |
| Malware Alert | 8 |
| Network Anomaly | 7 |
| Data Exposure | 6 |
| Benign | 6 |
| Ambiguous | 5 |
| **Total** | **50** |

The dataset is intended for experimentation, model development, and preliminary evaluation.

All records are synthetic examples rather than real security incident reports.

### Dataset Validation

Run the validation script:

```bash
python scripts/validate_dataset.py
```

The script checks dataset records for structural validity and reports validation errors.

Current validation result:

- Total records: 50
- Valid records: 50
- Errors: 0
- Result: PASS

A successful validation confirms dataset structure, not the predictive accuracy of the model.

## Model Evaluation

ThreatLens evaluates its classifier using leave-one-out cross-validation.

### Current Evaluation Results

| Metric | Result |
|---|---:|
| Dataset records | 50 |
| Cross-validation accuracy | 50.00% |
| Macro F1-score | 0.46 |

### Per-Category Performance

| Category | Precision | Recall | F1-score |
|---|---:|---:|---:|
| Account Compromise | 0.67 | 0.50 | 0.57 |
| Ambiguous | 0.18 | 0.40 | 0.25 |
| Benign | 0.50 | 0.33 | 0.40 |
| Data Exposure | 0.67 | 0.33 | 0.44 |
| Malware Alert | 0.83 | 0.62 | 0.71 |
| Network Anomaly | 0.50 | 0.14 | 0.22 |
| Phishing | 0.50 | 0.90 | 0.64 |

These are preliminary results from a small synthetic dataset. The model requires a larger and more diverse dataset, further testing, and improved category separation before it can be considered reliable for operational security use.

## Workflow

1. Launch the ThreatLens application.
2. Open the incident analysis interface.
3. Enter a cybersecurity incident description.
4. Submit the incident for analysis.
5. Review the predicted category and severity.
6. Examine the supporting evidence and explanation.
7. Review the recommended security actions.
8. Use the dashboard to monitor analysis statistics and incident history.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application and dashboard |
| Multinomial Naive Bayes | Machine-learning classification |
| Rule-Based Detection | Predefined threat indicator matching |
| JSON | Trained model storage |
| JSONL | Cybersecurity dataset storage |
| Regular Expressions | Text processing and indicator matching |
| Git | Version control |
| GitHub | Source code hosting |
| Streamlit Community Cloud | Application deployment |

## Project Structure

```text
ThreatLens/
│
├── app/
│   ├── __init__.py
│   ├── main.py                  # Streamlit dashboard
│   ├── analyzer.py              # Hybrid incident analysis
│   └── ml_classifier.py         # Naive Bayes implementation
│
├── dataset/
│   └── threatlens.jsonl         # Synthetic incident dataset
│
├── models/
│   └── threatlens_nb.json       # Trained ML model
│
├── scripts/
│   ├── train_model.py           # Model training and evaluation
│   └── validate_dataset.py      # Dataset validation
│
├── evaluation/
│   └── results.txt              # Model evaluation report
│
├── .gitignore                   # Git exclusions
├── README.md                    # Project documentation
└── requirements.txt             # Python dependencies
```

## Getting Started

### Requirements

- Git
- Python 3.11 or newer
- pip
- A code editor such as Visual Studio Code

### 1. Clone the Repository

Open a terminal and run:

```bash
git clone https://github.com/thota-sathwika/ThreatLens.git
cd ThreatLens
```

### 2. Create a Virtual Environment

**Windows PowerShell:**

```powershell
py -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Validate the Dataset

```bash
python scripts/validate_dataset.py
```

### 5. Train the Machine Learning Model

```bash
python scripts/train_model.py
```

This trains the classifier, evaluates it, and saves the trained model to the `models/` directory.

The trained model is already included in the repository, so retraining is optional when running the existing application.

## Running the Application Locally

Start the Streamlit application:

```bash
python -m streamlit run app/main.py
```

After the application starts, open the local URL displayed in your terminal.

The default Streamlit address is:

`http://localhost:8501`

## Deploy on Streamlit Community Cloud

ThreatLens can be deployed using Streamlit Community Cloud.

1. Push the project repository to GitHub.
2. Open [Streamlit Community Cloud](https://share.streamlit.io/).
3. Sign in using GitHub.
4. Select **Create app**.
5. Choose the `thota-sathwika/ThreatLens` repository.
6. Select the `main` branch.
7. Set the main file path to:

   `app/main.py`

8. Select **Deploy**.
9. Wait for the application to finish building.
10. Open the deployed application and test the incident analyzer.

The application uses the dependencies specified in `requirements.txt`.

## Requirements

The current runtime dependency is:

```text
streamlit==1.68.0
```

The machine-learning classifier uses Python standard-library modules and does not require scikit-learn.

## Responsible Use and Limitations

ThreatLens is an experimental cybersecurity incident-analysis project.

- Its predictions are preliminary assessments, not confirmed security diagnoses.
- Rule-based indicators may miss unfamiliar threats or match harmless text.
- Machine-learning performance is limited by the size and diversity of the current synthetic dataset.
- Severity levels and recommended actions should be reviewed by a qualified security professional.
- Do not submit real passwords, authentication tokens, confidential records, or sensitive personal information.
- ThreatLens should not be used as the sole basis for security decisions or incident-response actions.

## Future Improvements

- Expand the dataset with more diverse and representative examples.
- Improve classification performance across all seven categories.
- Add more robust evaluation using independent test data.
- Introduce confidence scores and improved uncertainty handling.
- Enhance explainability and evidence visualization.
- Add support for structured security logs and additional incident formats.
- Explore integration with threat intelligence sources.
- Improve automated testing and deployment workflows.

## Learning Outcomes

- Understanding cybersecurity incident classification.
- Implementing a hybrid rule-based and machine-learning system.
- Building a Multinomial Naive Bayes classifier.
- Working with text preprocessing and tokenization.
- Creating and validating a structured JSONL dataset.
- Evaluating machine-learning models using precision, recall, and F1-score.
- Building interactive dashboards using Streamlit.
- Organizing a modular Python project.
- Managing source code using Git and GitHub.
- Preparing a Python application for cloud deployment.

## Project Links

- **GitHub Repository:** https://github.com/thota-sathwika/ThreatLens
- **Live Application:** https://thota-sathwika-threatlens-ai.streamlit.app/
- **Kaggle Dataset:** https://www.kaggle.com/datasets/thotasathwika57/threatlens-cybersecurity-incident-dataset
- **Hugging Face Model:** https://huggingface.co/Thotasathwika/ThreatLens-Cybersecurity-Classifier
- **Dataset File:** `dataset/threatlens.jsonl`
- **Trained Model:** `models/threatlens_nb.json`
- **Evaluation Report:** `evaluation/results.txt`

## Author

**THOTA SATHWIKA**

B.Tech – Computer Science and Engineering

GitHub: [thota-sathwika](https://github.com/thota-sathwika)

---

*ThreatLens — Turning cybersecurity incident descriptions into structured security insights.*