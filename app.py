"""
CodeReason — Clinical ICD-10 Reasoning Engine
"""

import json
import re

import anthropic
import streamlit as st

st.set_page_config(
    page_title="CodeReason",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:ital,wght@0,300;0,400;0,500;0,600;0,700;1,400&display=swap');

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
    background: #f5f4f0 !important;
    font-family: 'Inter', system-ui, sans-serif !important;
    color: #1a1a2e !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #1a1a2e !important;
    border-right: none !important;
}
[data-testid="stSidebar"] * { color: #8888a8 !important; font-family: 'Inter', sans-serif !important; }
[data-testid="stSidebar"] strong { color: #c8c8e0 !important; }
[data-testid="stSidebar"] .sidebar-label { color: #5555aa !important; font-size: 10px; text-transform: uppercase; letter-spacing: 0.1em; }

/* Hide chrome */
#MainMenu, footer, header, [data-testid="stDecoration"] { display: none !important; }
[data-testid="stToolbar"] { display: none !important; }

/* Hide ALL sidebar toggle/collapse controls */
[data-testid="stSidebarCollapsedControl"] { display: none !important; }
[data-testid="collapsedControl"] { display: none !important; }
button[kind="header"] { display: none !important; }
[data-testid="stSidebarNav"] { display: none !important; }

/* Force sidebar open and fixed width */
[data-testid="stSidebar"] {
    min-width: 280px !important;
    max-width: 280px !important;
    transform: none !important;
}

/* Text inputs */
[data-testid="stTextInput"] input {
    background: #1a1a2e !important;
    border: 1px solid #2a2a4e !important;
    color: #c8c8e0 !important;
    border-radius: 6px !important;
    font-family: 'Inter', sans-serif !important;
}
[data-testid="stTextArea"] textarea {
    background: #ffffff !important;
    border: 1px solid #ddddd8 !important;
    color: #1a1a2e !important;
    border-radius: 8px !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.82rem !important;
    line-height: 1.7 !important;
}
[data-testid="stTextArea"] textarea:focus {
    border-color: #3b4fcc !important;
    box-shadow: 0 0 0 2px rgba(59,79,204,0.12) !important;
}

/* Selectbox */
[data-testid="stSelectbox"] > div > div {
    background: #ffffff !important;
    border: 1px solid #ddddd8 !important;
    color: #1a1a2e !important;
    border-radius: 8px !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.875rem !important;
}

/* Buttons */
[data-testid="stButton"] > button {
    background: #1a1a2e !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 8px !important;
    font-family: 'Inter', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.875rem !important;
    padding: 0.6rem 1.5rem !important;
    letter-spacing: 0.01em !important;
}
[data-testid="stButton"] > button:hover {
    background: #2a2a4e !important;
}

/* Tabs */
[data-testid="stTabs"] [role="tablist"] {
    background: transparent !important;
    border-bottom: 1px solid #ddddd8 !important;
    gap: 0 !important;
}
[data-testid="stTabs"] [role="tab"] {
    background: transparent !important;
    color: #888880 !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.875rem !important;
    font-weight: 500 !important;
    border: none !important;
    border-bottom: 2px solid transparent !important;
    padding: 0.75rem 1.25rem !important;
    margin-bottom: -1px !important;
}
[data-testid="stTabs"] [role="tab"][aria-selected="true"] {
    color: #1a1a2e !important;
    border-bottom: 2px solid #1a1a2e !important;
}

/* Spinner */
[data-testid="stSpinner"] > div { border-top-color: #3b4fcc !important; }

/* Alerts */
[data-testid="stAlert"] {
    background: #fff8e8 !important;
    border: 1px solid #f0d080 !important;
    border-radius: 8px !important;
    color: #7a6020 !important;
}

hr { border-color: #ddddd8 !important; margin: 1.5rem 0 !important; }

/* ── Custom components ── */
.page-hed {
    padding: 2rem 0 1.5rem;
    border-bottom: 1px solid #ddddd8;
    margin-bottom: 1.75rem;
}
.page-hed h1 {
    font-size: 1.5rem;
    font-weight: 700;
    color: #1a1a2e;
    letter-spacing: -0.02em;
    line-height: 1.2;
    margin-bottom: 0.3rem;
}
.page-hed p {
    font-size: 0.875rem;
    color: #888880;
}
.col-label {
    font-size: 0.7rem;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #888880;
    margin-bottom: 0.6rem;
}
.result-card {
    background: #ffffff;
    border: 1px solid #e8e8e2;
    border-radius: 10px;
    padding: 1.25rem 1.5rem;
    margin-bottom: 0.875rem;
}
.result-card.high  { border-left: 3px solid #2ea84a; }
.result-card.review { border-left: 3px solid #d97706; }
.rc-top {
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 1rem;
    margin-bottom: 0.5rem;
}
.rc-name {
    font-size: 0.95rem;
    font-weight: 600;
    color: #1a1a2e;
    line-height: 1.3;
}
.icd-chip {
    font-family: 'Inter', monospace;
    font-size: 0.78rem;
    font-weight: 600;
    background: #eeeeee;
    color: #1a1a2e;
    padding: 3px 10px;
    border-radius: 4px;
    white-space: nowrap;
    border: 1px solid #d8d8d0;
    letter-spacing: 0.04em;
}
.rc-desc {
    font-size: 0.75rem;
    color: #888880;
    margin-bottom: 0.75rem;
}
.evidence-strip {
    background: #f0f8f4;
    border-left: 2px solid #2ea84a;
    padding: 0.5rem 0.875rem;
    border-radius: 0 5px 5px 0;
    font-size: 0.8rem;
    color: #2a5a3a;
    font-style: italic;
    line-height: 1.6;
    margin-bottom: 0.5rem;
}
.evidence-strip .ev-label {
    font-style: normal;
    font-size: 0.65rem;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #2ea84a;
    display: block;
    margin-bottom: 3px;
}
.reasoning-strip {
    background: #f4f4f8;
    border: 1px solid #e0e0ea;
    padding: 0.5rem 0.875rem;
    border-radius: 5px;
    font-size: 0.8rem;
    color: #3a3a5a;
    line-height: 1.6;
    margin-bottom: 0.6rem;
}
.reasoning-strip .r-label {
    font-size: 0.65rem;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #5555aa;
    display: block;
    margin-bottom: 3px;
}
.badge-high {
    display: inline-flex;
    align-items: center;
    gap: 4px;
    font-size: 0.72rem;
    font-weight: 600;
    color: #2a6a38;
    background: #eaf7ee;
    border: 1px solid #b8e8c4;
    border-radius: 20px;
    padding: 2px 9px;
}
.badge-review {
    display: inline-flex;
    align-items: center;
    gap: 4px;
    font-size: 0.72rem;
    font-weight: 600;
    color: #92400e;
    background: #fff8ed;
    border: 1px solid #fcd080;
    border-radius: 20px;
    padding: 2px 9px;
}
.review-note-strip {
    background: #fff8ed;
    border: 1px solid #fcd080;
    border-radius: 5px;
    padding: 0.4rem 0.875rem;
    font-size: 0.78rem;
    color: #7a5010;
    margin-top: 0.5rem;
}
.summary-row {
    display: flex;
    align-items: center;
    gap: 1.25rem;
    margin-bottom: 1.25rem;
    padding-bottom: 1rem;
    border-bottom: 1px solid #e8e8e2;
}
.sum-num { font-size: 1.5rem; font-weight: 700; color: #1a1a2e; line-height: 1; }
.sum-lbl { font-size: 0.7rem; color: #888880; text-transform: uppercase; letter-spacing: 0.06em; }
.empty-state {
    background: #ffffff;
    border: 1px dashed #d8d8d0;
    border-radius: 10px;
    padding: 2.5rem 2rem;
    text-align: center;
    color: #aaa;
    font-size: 0.875rem;
}
.score-ring {
    width: 96px; height: 96px; border-radius: 50%;
    display: flex; flex-direction: column;
    align-items: center; justify-content: center;
    margin: 0 auto 0.75rem;
    border: 3px solid;
}
.score-n { font-size: 1.6rem; font-weight: 700; line-height: 1; }
.score-d { font-size: 0.6rem; color: #888880; margin-top: 1px; }
.sig-row  { display: flex; align-items: center; gap: 10px; margin-bottom: 7px; }
.sig-name { font-size: 0.78rem; color: #555550; min-width: 175px; }
.sig-bg   { flex: 1; height: 4px; background: #e8e8e2; border-radius: 2px; overflow: hidden; }
.sig-fill { height: 100%; border-radius: 2px; }
.sig-val  { font-size: 0.72rem; color: #888880; min-width: 24px; text-align: right; }
.verdict-good   { background:#eaf7ee; color:#2a6a38; border:1px solid #b8e8c4; border-radius:20px; padding:3px 12px; font-size:0.78rem; font-weight:600; display:inline-block; }
.verdict-warn   { background:#fff8ed; color:#92400e; border:1px solid #fcd080; border-radius:20px; padding:3px 12px; font-size:0.78rem; font-weight:600; display:inline-block; }
.verdict-bad    { background:#fff0f0; color:#991b1b; border:1px solid #fca5a5; border-radius:20px; padding:3px 12px; font-size:0.78rem; font-weight:600; display:inline-block; }
.summary-box {
    background: #f8f8f5;
    border: 1px solid #e0e0d8;
    border-radius: 8px;
    padding: 0.875rem 1rem;
    font-size: 0.82rem;
    color: #444440;
    line-height: 1.65;
    margin-top: 1rem;
}
.summary-box .sb-label { font-size:0.65rem; font-weight:600; letter-spacing:0.08em; text-transform:uppercase; color:#888880; display:block; margin-bottom:5px; }
</style>
""",
    unsafe_allow_html=True,
)

# ── Data ──────────────────────────────────────────────────────────────────────
SAMPLE_NOTES = {
    "Diabetes + Neuropathy": """PATIENT: 58-year-old male
DATE OF VISIT: 06/20/2026
CHIEF COMPLAINT: Worsening tingling and numbness in bilateral feet.

HISTORY OF PRESENT ILLNESS:
Patient is a 58-year-old male with a 14-year history of Type 2 diabetes mellitus, currently managed on metformin 1000 mg BID and glipizide 10 mg daily. He reports progressive tingling and burning pain in both feet over the past eight months, worse at night, consistent with peripheral neuropathy. HbA1c today is 9.2%, reflecting suboptimal glycemic control. He also has chronic kidney disease stage 3 (eGFR 42 mL/min/1.73m2), with protein noted on urinalysis consistent with diabetic nephropathy. No retinal exam in the past 18 months; ophthalmology referral placed.

PHYSICAL EXAMINATION:
Decreased monofilament sensation bilaterally in plantar aspects of both feet. Absent ankle reflexes. No open wounds. BP 148/92 mmHg.

ASSESSMENT:
1. Type 2 diabetes mellitus with diabetic peripheral neuropathy, poor glycemic control
2. Diabetic chronic kidney disease, stage 3
3. Hypertension, uncontrolled
4. Suspected diabetic retinopathy, pending ophthalmologic evaluation

PLAN: Increase metformin; add SGLT2 inhibitor for renal protection. Nephrology referral. Gabapentin 300 mg TID for neuropathic pain. Recheck HbA1c in 3 months.""",
    "Cardiology Discharge": """PATIENT: 72-year-old female
DISCHARGE DIAGNOSIS: Acute decompensated heart failure with reduced ejection fraction

HISTORY: Presented with 5-day history of progressive dyspnea on exertion, orthopnea (3-pillow), bilateral lower extremity edema to the knees. Known ischemic cardiomyopathy with EF 30-35% (2024 echo). Atrial fibrillation, on apixaban. Troponin negative x2. BNP 2,840 pg/mL on admission.

HOSPITAL COURSE: IV furosemide diuresis. Repeat echo EF 32%, no acute valvular pathology. Metoprolol succinate for rate control. Oral diuretics day 3, edema resolved.

COMORBIDITIES: Hypertension (controlled on lisinopril), hyperlipidemia (rosuvastatin), type 2 diabetes mellitus (diet-controlled, A1c 6.8%), CKD stage 2.

DISCHARGE MEDS: Apixaban 5 mg BID, furosemide 40 mg daily, metoprolol succinate 50 mg, lisinopril 10 mg, rosuvastatin 20 mg.""",
    "Orthopedic Post-Op": """PATIENT: 45-year-old male, postal worker
PROCEDURE: Right total knee arthroplasty

PREOP: Severe primary osteoarthritis right knee with valgus deformity. Refractory to PT, corticosteroid injections, NSAIDs x2 years. X-ray: complete joint space obliteration, subchondral sclerosis, osteophytes.

OPERATIVE: Grade IV chondromalacia medial and lateral compartments. ACL intact and retained. Cemented prosthesis, satisfactory alignment.

POD 2: Ambulating with PT, full weight bearing with walker. Pain controlled on acetaminophen scheduled and oxycodone 5 mg PRN. Enoxaparin for DVT prophylaxis. Wound intact, no erythema or drainage.

PMH: HTN (controlled), obesity BMI 34.2, NKDA.""",
    "Pulmonology Consult": """PATIENT: 67-year-old male, former smoker 35 pack-years, quit 2018
CONSULT: COPD exacerbation and respiratory failure

HPI: 3-day worsening productive cough (purulent), fever 38.9C, dyspnea at rest. ABG on 2L NC: pH 7.32, pCO2 54, pO2 58. CXR: RLL infiltrate. Sputum pending. COPD GOLD Stage III (FEV1 42% predicted). On tiotropium and albuterol MDI PRN.

IMPRESSION: Acute exacerbation severe COPD with community-acquired pneumonia RLL, resulting in acute-on-chronic hypercapnic respiratory failure. No intubation indication; starting BiPAP.

ADDITIONAL DX: Pulmonary hypertension moderate (RVSP 52 mmHg), nicotine dependence in remission, moderate malnutrition (albumin 2.8 g/dL), essential hypertension.

PLAN: IV azithromycin + ceftriaxone, systemic steroids, nebs q4h, BiPAP overnight.""",
    "[Synthetic — Demo Only]": """The patient is a 55-year-old male who presented to the clinic with chest pain.
The chest pain was moderate in severity. The patient had a history of hypertension.
The hypertension was being managed with medication. The patient also had diabetes.
The diabetes was type 2 in nature. The physical examination was within normal limits.
The vital signs were stable. The laboratory results were reviewed and noted.
The plan was to perform further diagnostic testing to evaluate the patient.
The patient was advised to follow up with the primary care physician.""",
}

CODING_PROMPT = """You are a clinical medical coder for a healthcare payer. Analyze the clinical note and extract every documented diagnosis.

For each diagnosis return a JSON object. Return ONLY a JSON array — no text before or after, no markdown, no code fences, no backticks.

Each object must have exactly these keys:
- "diagnosis": string, the condition name
- "icd10_code": string, most specific ICD-10-CM code supported by the note
- "icd10_description": string, the official code description
- "supporting_evidence": string, exact quoted text from the note that documents this condition
- "reasoning": string, why this specific code rather than a less-specific alternative (name the alternatives you considered)
- "confidence": string, exactly "High" or "Needs Human Review"
- "review_reason": string, empty string if High, otherwise what the reviewer needs to verify

Start your response with [ and end with ]. Do not add commentary. Do not self-correct. Output the array and stop."""

DEEPFAKE_PROMPT = """You are analyzing a clinical note for signs that it may be AI-generated or fraudulently fabricated.

Score each signal from 0 to 10 where 10 means highly suspicious (artificial). Real clinical notes have irregular sentence lengths, dense abbreviations, negation patterns, specific numbers, and occasional informal phrasing.

Return ONLY a JSON object — no text before or after, no markdown, no code fences, no backticks. Start your response with { and end with }.

{
  "overall_authenticity_score": <integer 0-100 where 100 = definitely authentic>,
  "verdict": "<Likely Authentic|Possibly Synthetic|Flag for Review>",
  "signals": {
    "sentence_uniformity": <0-10>,
    "missing_abbreviations": <0-10>,
    "grammar_perfection": <0-10>,
    "missing_negations": <0-10>,
    "vague_specificity": <0-10>,
    "temporal_issues": <0-10>
  },
  "summary": "<2 sentences for the human reviewer, plain language>"
}"""


def extract_json(raw: str):
    raw = raw.strip()
    # Strip any markdown code fences (```json ... ``` or ``` ... ```)
    raw = re.sub(r"^```(?:json)?\s*", "", raw, flags=re.IGNORECASE)
    raw = re.sub(r"\s*```$", "", raw)
    raw = raw.strip()
    # Try direct parse first
    try:
        return json.loads(raw)
    except Exception:
        pass
    # Try extracting array
    m = re.search(r"(\[.*\])", raw, re.DOTALL)
    if m:
        try:
            return json.loads(m.group(1))
        except Exception:
            pass
    # Try extracting object
    m = re.search(r"(\{.*\})", raw, re.DOTALL)
    if m:
        try:
            return json.loads(m.group(1))
        except Exception:
            pass
    raise ValueError("No JSON found")


def call_claude(system_prompt: str, note: str, key: str):
    client = anthropic.Anthropic(api_key=key)
    msg = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=3000,
        system=system_prompt,
        messages=[{"role": "user", "content": note}],
    )
    return msg.content[0].text


# ── API key — loaded from secrets only, never exposed in UI ──────────────────
try:
    api_key = st.secrets["ANTHROPIC_API_KEY"]
except Exception:
    api_key = ""

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(
        """
<style>
[data-testid="stSidebar"] {
    background: linear-gradient(160deg, #0d1b2a 0%, #1a1a2e 60%, #12102a 100%) !important;
}
.sb-logo {
    display: flex; align-items: center; gap: 10px;
    padding: 1.75rem 0 1.25rem;
    border-bottom: 1px solid rgba(255,255,255,0.08);
    margin-bottom: 1.5rem;
}
.sb-logo-icon {
    width: 36px; height: 36px; border-radius: 8px;
    background: rgba(59,79,204,0.25);
    border: 1px solid rgba(59,79,204,0.4);
    display: flex; align-items: center; justify-content: center;
    font-size: 18px;
}
.sb-logo-text { line-height: 1.2; }
.sb-logo-name { font-size: 0.8rem; font-weight: 700; color: #c8c8e8; letter-spacing: 0.04em; }
.sb-logo-sub  { font-size: 0.65rem; color: #5555aa; letter-spacing: 0.06em; text-transform: uppercase; }

.sb-section { margin-bottom: 1.5rem; }
.sb-section-label {
    font-size: 0.6rem; font-weight: 700; letter-spacing: 0.14em;
    text-transform: uppercase; color: #4444aa;
    margin-bottom: 0.6rem; display: block;
}
.sb-card {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 8px;
    padding: 0.875rem 1rem;
    margin-bottom: 0.5rem;
}
.sb-card-title { font-size: 0.78rem; font-weight: 600; color: #a8a8d0; margin-bottom: 3px; }
.sb-card-body  { font-size: 0.73rem; color: #606080; line-height: 1.55; }

.sb-stat-row { display: flex; gap: 8px; margin-bottom: 0.5rem; }
.sb-stat {
    flex: 1;
    background: rgba(59,79,204,0.1);
    border: 1px solid rgba(59,79,204,0.2);
    border-radius: 7px;
    padding: 0.6rem 0.5rem;
    text-align: center;
}
.sb-stat-n   { font-size: 1rem; font-weight: 700; color: #7888ee; line-height: 1; }
.sb-stat-lbl { font-size: 0.58rem; color: #4444aa; text-transform: uppercase; letter-spacing: 0.06em; margin-top: 2px; }

.sb-tag {
    display: inline-block;
    font-size: 0.62rem; font-weight: 600;
    padding: 2px 8px; border-radius: 20px;
    margin: 2px 2px 0 0;
    background: rgba(59,79,204,0.12);
    border: 1px solid rgba(59,79,204,0.25);
    color: #7888ee;
}
.sb-footer {
    border-top: 1px solid rgba(255,255,255,0.06);
    padding-top: 1rem;
    margin-top: 1rem;
}
.sb-footer-row { display: flex; align-items: center; justify-content: space-between; }
.sb-footer-label { font-size: 0.65rem; color: #3a3a7a; }
.sb-footer-val   { font-size: 0.65rem; color: #5555aa; font-family: monospace; }
.sb-status {
    display: flex; align-items: center; gap: 6px;
    font-size: 0.7rem; color: #4a9a5a;
    margin-top: 0.75rem;
}
.sb-status-dot {
    width: 6px; height: 6px; border-radius: 50%;
    background: #2ea84a;
    box-shadow: 0 0 6px rgba(46,168,74,0.5);
}
</style>

<div class="sb-logo">
  <div class="sb-logo-icon">⚕</div>
  <div class="sb-logo-text">
    <div class="sb-logo-name">CodeReason</div>
    <div class="sb-logo-sub">Clinical Reasoning Engine</div>
  </div>
</div>

<div class="sb-section">
  <span class="sb-section-label">What this does</span>
  <div class="sb-card">
    <div class="sb-card-title">ICD-10 Reasoning Coder</div>
    <div class="sb-card-body">Extracts diagnoses from clinical notes and maps them to ICD-10-CM codes with a full chain-of-thought reasoning trace — citing the exact evidence from the note for each code.</div>
  </div>
  <div class="sb-card">
    <div class="sb-card-title">Synthetic Document Detection</div>
    <div class="sb-card-body">Scores clinical notes across 6 statistical signals to identify AI-generated or manipulated documentation — the fraud vector that rules-based NLP cannot catch.</div>
  </div>
</div>

<div class="sb-section">
  <span class="sb-section-label">Technologies</span>
  <span class="sb-tag">CodeReason</span>
  <span class="sb-tag">Claude Sonnet 4.6</span>
  <span class="sb-tag">Anthropic API</span>
  <span class="sb-tag">Clinical NLP</span>
  <span class="sb-tag">ICD-10-CM</span>
  <span class="sb-tag">Streamlit</span>
  <span class="sb-tag">Reasoning Traces</span>
</div>

<div class="sb-footer">
  <div class="sb-footer-row">
    <span class="sb-footer-label">Model</span>
    <span class="sb-footer-val">claude-sonnet-4-6</span>
  </div>
  <div class="sb-footer-row" style="margin-top:4px;">
    <span class="sb-footer-label">Assessment</span>
    <span class="sb-footer-val">CodeReason · 2026</span>
  </div>
  <div class="sb-status">
    <div class="sb-status-dot"></div>
    API connected
  </div>
</div>
""",
        unsafe_allow_html=True,
    )

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown(
    """
<div class="page-hed">
  <h1>CodeReason</h1>
  <p>Clinical ICD-10 Reasoning Engine · Evidence-cited coding with human-review flagging</p>
</div>
""",
    unsafe_allow_html=True,
)

tab1, tab2 = st.tabs(
    ["ICD-10 Coding  ·  Reasoning Traces", "Synthetic Document Detection"]
)

# ─── TAB 1 ───────────────────────────────────────────────────────────────────
with tab1:
    left, right = st.columns([1, 1], gap="large")

    with left:
        st.markdown(
            '<div class="col-label">Clinical Note</div>', unsafe_allow_html=True
        )

        # Sync session state when selection changes
        choice = st.selectbox(
            "note_select",
            list(SAMPLE_NOTES.keys()),
            label_visibility="collapsed",
            key="t1_select",
        )
        # Force update session state key to match current selection
        note_key = f"note_{choice}"
        if (
            note_key not in st.session_state
            or st.session_state.get("_last_t1_choice") != choice
        ):
            st.session_state[note_key] = SAMPLE_NOTES[choice]
            st.session_state["_last_t1_choice"] = choice

        note_text = st.text_area(
            "note_body",
            height=420,
            label_visibility="collapsed",
            key=note_key,
        )
        analyze = st.button(
            "Analyze Note →", type="primary", use_container_width=True, key="t1_run"
        )

    with right:
        st.markdown(
            '<div class="col-label">ICD-10 Output</div>', unsafe_allow_html=True
        )

        if analyze:
            if not api_key:
                st.error(
                    "API key not found. Add ANTHROPIC_API_KEY to .streamlit/secrets.toml"
                )
            elif not note_text.strip():
                st.warning("Note is empty.")
            else:
                with st.spinner("Analyzing clinical note…"):
                    try:
                        raw = call_claude(CODING_PROMPT, note_text, api_key)
                        results = extract_json(raw)

                        n = len(results)
                        n_high = sum(
                            1 for r in results if r.get("confidence") == "High"
                        )
                        n_rev = n - n_high

                        st.markdown(
                            f"""
<div class="summary-row">
  <div><div class="sum-num">{n}</div><div class="sum-lbl">diagnoses</div></div>
  <div><span class="badge-high">✓ {n_high} confirmed</span></div>
  <div><span class="badge-review">⚑ {n_rev} review</span></div>
</div>""",
                            unsafe_allow_html=True,
                        )

                        for r in results:
                            is_rev = r.get("confidence") != "High"
                            card_cls = "review" if is_rev else "high"
                            badge_cls = "badge-review" if is_rev else "badge-high"
                            badge_txt = (
                                "⚑ Needs Human Review"
                                if is_rev
                                else "✓ High Confidence"
                            )
                            rev_html = ""
                            if is_rev and r.get("review_reason"):
                                rev_html = f'<div class="review-note-strip">Reviewer note: {r["review_reason"]}</div>'

                            st.markdown(
                                f"""
<div class="result-card {card_cls}">
  <div class="rc-top">
    <div class="rc-name">{r.get("diagnosis","")}</div>
    <span class="icd-chip">{r.get("icd10_code","")}</span>
  </div>
  <div class="rc-desc">{r.get("icd10_description","")}</div>
  <div class="evidence-strip">
    <span class="ev-label">Evidence</span>
    {r.get("supporting_evidence","")}
  </div>
  <div class="reasoning-strip">
    <span class="r-label">Reasoning</span>
    {r.get("reasoning","")}
  </div>
  <span class="{badge_cls}">{badge_txt}</span>
  {rev_html}
</div>""",
                                unsafe_allow_html=True,
                            )

                    except (json.JSONDecodeError, ValueError):
                        st.error("JSON parse failed. Raw output:")
                        st.code(raw)
                    except anthropic.AuthenticationError:
                        st.error("Invalid API key.")
                    except Exception as e:
                        st.error(f"Error: {e}")
        else:
            st.markdown(
                """
<div class="empty-state">
  Select a note and click <strong>Analyze Note →</strong><br><br>
  <span style="color:#bbb; font-size:0.8rem;">Best demo: "Diabetes + Neuropathy" — shows E11.40 vs E11.65 vs E11.9 specificity reasoning</span>
</div>""",
                unsafe_allow_html=True,
            )

# ─── TAB 2 ───────────────────────────────────────────────────────────────────
with tab2:
    st.markdown(
        '<p style="font-size:0.875rem; color:#666660; margin-bottom:1.25rem;">Identifies statistical signals of AI-generated or manipulated clinical documentation — the fraud vector that rules-based NLP cannot detect.</p>',
        unsafe_allow_html=True,
    )

    left2, right2 = st.columns([1, 1], gap="large")

    with left2:
        st.markdown(
            '<div class="col-label">Clinical Note</div>', unsafe_allow_html=True
        )
        choice2 = st.selectbox(
            "note_select2",
            list(SAMPLE_NOTES.keys()),
            label_visibility="collapsed",
            key="t2_select",
        )
        df_key = f"df_{choice2}"
        if (
            df_key not in st.session_state
            or st.session_state.get("_last_t2_choice") != choice2
        ):
            st.session_state[df_key] = SAMPLE_NOTES[choice2]
            st.session_state["_last_t2_choice"] = choice2

        note2 = st.text_area(
            "note_body2",
            height=400,
            label_visibility="collapsed",
            key=df_key,
        )
        check = st.button(
            "Check Authenticity →",
            type="primary",
            use_container_width=True,
            key="t2_run",
        )

    with right2:
        st.markdown(
            '<div class="col-label">Authenticity Analysis</div>', unsafe_allow_html=True
        )

        if check:
            if not api_key:
                st.error(
                    "API key not found. Add ANTHROPIC_API_KEY to .streamlit/secrets.toml"
                )
            elif not note2.strip():
                st.warning("Note is empty.")
            else:
                with st.spinner("Analyzing…"):
                    try:
                        raw2 = call_claude(DEEPFAKE_PROMPT, note2, api_key)
                        result = extract_json(raw2)

                        score = result.get("overall_authenticity_score", 50)
                        verdict = result.get("verdict", "—")
                        signals = result.get("signals", {})
                        summary = result.get("summary", "")

                        if score >= 70:
                            ring_color, verdict_cls = "#2ea84a", "verdict-good"
                        elif score >= 45:
                            ring_color, verdict_cls = "#d97706", "verdict-warn"
                        else:
                            ring_color, verdict_cls = "#dc2626", "verdict-bad"

                        st.markdown(
                            f"""
<div style="text-align:center; padding:1rem 0 0.75rem;">
  <div class="score-ring" style="border-color:{ring_color};">
    <div class="score-n" style="color:{ring_color};">{score}</div>
    <div class="score-d">/100</div>
  </div>
  <span class="{verdict_cls}">{verdict}</span>
</div>
<hr>
<div style="font-size:0.65rem;font-weight:700;letter-spacing:0.1em;text-transform:uppercase;color:#888880;margin-bottom:10px;">Signal breakdown · higher = more suspicious</div>
""",
                            unsafe_allow_html=True,
                        )

                        sig_labels = {
                            "sentence_uniformity": "Sentence uniformity",
                            "missing_abbreviations": "Missing abbreviations",
                            "grammar_perfection": "Grammar perfection",
                            "missing_negations": "Missing negations",
                            "vague_specificity": "Vague clinical detail",
                            "temporal_issues": "Temporal inconsistency",
                        }
                        for key_s, lbl in sig_labels.items():
                            v = signals.get(key_s, 0)
                            c = (
                                "#2ea84a"
                                if v <= 3
                                else "#d97706" if v <= 6 else "#dc2626"
                            )
                            st.markdown(
                                f"""
<div class="sig-row">
  <div class="sig-name">{lbl}</div>
  <div class="sig-bg"><div class="sig-fill" style="width:{v*10}%;background:{c};"></div></div>
  <div class="sig-val">{v}</div>
</div>""",
                                unsafe_allow_html=True,
                            )

                        st.markdown(
                            f"""
<div class="summary-box">
  <span class="sb-label">Reviewer summary</span>
  {summary}
</div>""",
                            unsafe_allow_html=True,
                        )

                    except (json.JSONDecodeError, ValueError):
                        st.error("Parse failed:")
                        st.code(raw2)
                    except anthropic.AuthenticationError:
                        st.error("Invalid API key.")
                    except Exception as e:
                        st.error(f"Error: {e}")
        else:
            st.markdown(
                """
<div class="empty-state">
  Select a note and click <strong>Check Authenticity →</strong>
</div>""",
                unsafe_allow_html=True,
            )

st.markdown(
    '<div style="text-align:center;font-size:0.7rem;color:#bbb;padding:2rem 0 1rem;border-top:1px solid #e8e8e2;margin-top:2rem;">CodeReason · Clinical ICD-10 Reasoning Engine · All final coding decisions made by human reviewers</div>',
    unsafe_allow_html=True,
)
