# STRUCTURA-AI
### Physical Engineering Intelligence Platform

STRUCTURA-AI is a Streamlit-based engineering research dashboard for exploring structural analysis workflows, computational evidence, engineering decisions, and benchmark readiness.

**Project status:** Preliminary — Engineering Validation Open
**PLE official benchmark:** Pending

## Dashboard Workspaces

### 1. Command Center - project overview and engineering status
![Command Center](screenshots/01-command-center.png)

### 2. Structural Calculator - preliminary structural calculations
![Structural Calculator](screenshots/02-structural-calculator.png)

### 3. Evidence Explorer - computational outputs and supporting evidence
![Evidence Explorer](screenshots/03-evidence-explorer.png)

### 4. Decision Register - engineering decisions and unresolved requirements
![Decision Register](screenshots/04-decision-register.png)

### 5. AI Benchmark Lab - AI evaluation and benchmark workspace
![AI Benchmark Lab](screenshots/05-ai-benchmark-lab.png)

### 6. Report Studio- structured engineering reporting
![Report Studio](screenshots/06-report-studio.png)

## Features
- Engineering project command center
- Interactive axial stress calculator
- Phase-based computational evidence exploration
- Searchable CSV evidence and numerical summaries
- Engineering decision tracking
- AI benchmark comparison workspace
- Markdown, JSON, and PDF report generation
- Automated browser demonstration and screenshot capture

## Technology
- Python
- Streamlit
- Pandas
- Plotly
- ReportLab
- OpenPyXL
- Playwright (optional, for automated screenshots)

## Installation

```powershell
git clone https://github.com/jcdumlao14/structura-ai-dashboard.git
cd structura-ai-dashboard
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

Open the local address displayed by Streamlit, normally http://localhost:8501.

## Evidence Data

The full Phase 1–5 engineering evidence archive is maintained separately because of its size. To populate Evidence Explorer, place the corresponding phase output folders under data/phase1 through data/phase5.

The complete evidence archive is not included in this public repository.

## Research Scope and Limitations

STRUCTURA-AI is a research and demonstration platform.
- Engineering validation remains open.
- Official PLE benchmark results are pending.
- Displayed calculations and research evidence do not constitute professional engineering approval.
- The platform is not a substitute for independent engineering review, applicable building codes, or qualified professional judgment.
- No construction approval or structural certification is claimed.

## Repository Structure

```text
structura-ai-dashboard/
|-- app.py
|-- index.html
|-- requirements.txt
|-- capture_structura_demo.py
|-- screenshots/
|-- README.md
|-- .gitignore
```

## Related Repositories
- [STRUCTURA-AI Research](https://github.com/jcdumlao14/structura-ai)
- [STRUCTURA-AI Dashboard](https://github.com/jcdumlao14/structura-ai-dashboard)

STRUCTURA-AI Engineering Intelligence Platform
Research demonstration | 2026
