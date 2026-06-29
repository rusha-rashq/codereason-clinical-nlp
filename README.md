# CodeReason – Clinical NLP for Healthcare

A Proof of Concept (POC) developed as part of the Cotiviti Intern Assessment.

CodeReason demonstrates how Large Language Models (LLMs) can assist clinical coding by extracting diagnoses from unstructured clinical notes, suggesting ICD-10 codes, providing evidence-backed coding rationales, and flagging cases that require human review. The application also includes a prototype for detecting potentially AI-generated clinical documentation.

## Features

- AI-assisted ICD-10 code recommendation
- Evidence-backed coding rationale
- Human review confidence indicators
- Synthetic clinical document detection

## Tech Stack

- Python
- Streamlit
- Claude Sonnet 4.6 via Anthropic Claude API
- MTSamples Clinical Note

## Project Structure

```
.
├── app.py                  # Main Streamlit application
├── requirements.txt        # Python dependencies
├── .streamlit/
│   └── secrets.toml        # API configuration (not included in repository)
├── README.md
├── Cotiviti_Intern_Assessment_Report.docx
├── Cotiviti_Presentation_Final_CodeReason.pptx
├── Cotiviti_Video_Presentation.mp4
└── .gitignore
```

## Running Locally

1. Clone the repository.

```bash
git clone <repository-url>
cd <repository-name>
```

2. Install dependencies.

```bash
pip install -r requirements.txt
```

3. Create `.streamlit/secrets.toml`

```toml
ANTHROPIC_API_KEY = "your_api_key_here"
```

4. Start the application.

```bash
streamlit run app.py
```

## Repository Contents

This repository includes:

- **Clinical NLP Proof of Concept** (Streamlit application)
- **Assessment Report** (`.docx`)
- **Presentation Slides** (`.pptx`)
- **Presentation Video** (`.mp4`)

## Disclaimer

This project is a proof of concept created for the Cotiviti Intern Assessment. It is intended for demonstration and educational purposes only and is **not** a clinical decision support system. Final coding decisions should always be made by qualified healthcare professionals.
