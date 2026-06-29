# CodeReason – Clinical NLP for Healthcare

A Proof of Concept (POC) developed as part of the Cotiviti Intern Assessment.

CodeReason demonstrates how Large Language Models (LLMs) can assist clinical coding by extracting diagnoses from unstructured clinical notes, suggesting ICD-10 codes, providing evidence-backed coding rationales, and flagging cases that require human review. The application also includes a prototype for detecting potentially AI-generated clinical documentation.

## Features

* AI-assisted ICD-10 code recommendation
* Evidence-backed coding rationale
* Human review confidence indicators
* Synthetic clinical document detection

## Tech Stack

* Python
* Streamlit
* Anthropic Claude API (Claude Sonnet 4.6)
* MTSamples Clinical Notes

## Project Structure

```text
.
├── app.py
├── requirements.txt
├── .streamlit/
│   └── secrets.toml        # API configuration (not included in the repository)
├── README.md
├── Cotiviti Intern Assessment Report - Rushali Dhar - Purdue University.docx
├── Cotiviti_Presentation_Final - CodeReason.pptx
├── Cotiviti Video Presentation.mp4
└── .gitignore
```

## Running Locally

1. Clone the repository.

```bash
git clone <codereason-clinical-nlp>
cd <codereason-clinical-nlp>
```

2. Install the required dependencies.

```bash
pip install -r requirements.txt
```

3. Create `.streamlit/secrets.toml`

```toml
ANTHROPIC_API_KEY = "your_api_key_here"
```

4. Launch the application.

```bash
streamlit run app.py
```

## Repository Contents

This repository contains all deliverables for the Cotiviti Intern Assessment:

* **Clinical NLP Proof of Concept** (`app.py`)
* **Assessment Report** (`Cotiviti Intern Assessment Report - Rushali Dhar - Purdue University.docx`)
* **Presentation Slides** (`Cotiviti_Presentation_Final - CodeReason.pptx`)
* **Presentation Video** (`Cotiviti Video Presentation.mp4`)

## Disclaimer

This project is a proof of concept created for the Cotiviti Intern Assessment. It is intended for demonstration and educational purposes only and is **not** a clinical decision support system. Final coding decisions should always be made by qualified healthcare professionals.
