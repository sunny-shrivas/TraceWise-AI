# TraceWise AI

**One Design Change. Complete Engineering Impact.**

**A SUNIST.AI product**

TraceWise AI is a multi-agent engineering change impact analysis platform built for Hackathon 2026. It helps engineering teams understand how a proposed design change can affect connected components, documents, requirements, tests, and other engineering artifacts.

Created within the **SUNIST.AI** ecosystem, TraceWise AI demonstrates how agentic AI and engineering knowledge graphs can support complex change-impact workflows.

> **Project status:** Hackathon / portfolio project. Results are decision-support outputs and should be reviewed by qualified engineering stakeholders before being used for real design or safety decisions.

## Key capabilities

- **Natural-language change analysis** using the Gemini API.
- **Multi-agent workflow** for change understanding, traceability, risk assessment, report generation, and ticket drafting.
- **Knowledge-graph traceability** to identify potentially impacted engineering artifacts and dependencies.
- **Risk assessment** with severity and supporting rationale.
- **Engineering file ingestion** for supported PDF, DOCX, and Excel inputs.
- **Impact reporting** with structured results.
- **Accuracy evaluation** using reference/ground-truth artifact mappings and metrics such as precision, recall, and F1.
- **JIRA-style ticket generation** to prepare a ticket draft from the analysis.

## How it works

1. **Describe the change** — enter an engineering change request in plain language.
2. **Analyze the request** — the Change Agent extracts the relevant component and change details with Gemini.
3. **Trace dependencies** — the Traceability Agent uses the engineering relationships and graph data to identify potentially impacted artifacts.
4. **Assess risk** — the Risk Agent evaluates the impact and produces risk findings.
5. **Evaluate and report** — the Accuracy Engine compares predicted artifacts with the available ground truth; the Report Agent prepares the impact report.
6. **Prepare a ticket** — the JIRA Agent generates a structured ticket draft.

## Architecture

```mermaid
flowchart TD
    U[Engineering change request] --> A[Streamlit application]
    A --> O[Orchestrator]
    O --> C[Change Agent]
    C --> T[Traceability Agent]
    T <--> G[Engineering knowledge graph]
    T --> R[Risk Agent]
    R --> E[Accuracy Engine]
    E --> P[Report Agent]
    P --> J[JIRA Agent]
    J --> D[Impact dashboard and outputs]
    B[SUNIST.AI] -. product ecosystem .-> A
```

### Agents and supporting modules

| Component | Responsibility |
|---|---|
| Change Agent | Interprets the engineering change request |
| Traceability Agent | Finds related and potentially impacted artifacts |
| Risk Agent | Assesses potential engineering risks |
| Report Agent | Produces a structured impact report |
| JIRA Agent | Generates a JIRA-style ticket draft |
| Accuracy Engine | Compares predicted artifacts with reference data |
| Orchestrator | Coordinates the analysis workflow |

## Technology stack

- **Language:** Python
- **AI:** Google Gemini API (`google-genai`)
- **Application:** Streamlit
- **Graph processing:** NetworkX
- **Data processing:** Pandas, OpenPyXL
- **Document parsing:** PyMuPDF, python-docx, OpenPyXL
- **Evaluation:** Precision, recall, F1, and related traceability metrics

## Repository structure

```text
.
├── agents/                 # Change, traceability, risk, report, JIRA agents and orchestrator
├── data/                   # Engineering artifacts and relationship data
├── dataset/                # Dataset generation and loading utilities
├── evaluation/             # Accuracy engine and ground-truth mappings
├── graph/                  # Knowledge-graph construction, traversal, visualization
├── Hackathon_Project/      # Hackathon sample documents, spreadsheets and graph data
├── lib/                    # Front-end visualization assets
├── parsers/                # PDF, DOCX, Excel and file parsing
├── utils/                  # Gemini client and shared utilities
├── app.py                  # Streamlit application entry point
├── graph.html              # Graph visualization page
├── requirements.txt        # Python dependencies
└── README.md
```

## Getting started

### 1. Prerequisites

- Python 3.10 or newer
- pip
- A Google Gemini API key

### 2. Clone the repository

```bash
git clone https://github.com/sunny-shrivas/TraceWise-AI.git
cd TraceWise-AI
```

### 3. Create and activate a virtual environment

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Configure your API key

Create a file named `.env` in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

The application loads the key from the environment. **Never commit your real `.env` file or publish API keys.** The repository's `.gitignore` excludes `.env`.

### 6. Run the application

```bash
streamlit run app.py
```

Open the local URL printed by Streamlit (usually http://localhost:8501).

## Using TraceWise AI

1. Start the Streamlit application.
2. Enter an engineering change request in the change description field.
3. Optionally upload supported engineering documents when prompted by the application.
4. Run the analysis.
5. Review the change summary, impacted artifacts, risk findings, graph, report, accuracy results, and generated ticket draft in the dashboard.

Example change request:

```text
Increase battery capacity from 50Ah to 70Ah
```

Other useful examples include changes to coolant flow rate, inverter switching frequency, high-voltage interlock debounce time, and cell-balancing thresholds.

## Accuracy evaluation

The evaluation module is in `evaluation/accuracy_engine.py`, with reference mappings in `evaluation/ground_truth.json`.

The evaluation compares predicted impacted artifacts with the configured expected artifacts and reports metrics including:

- **Precision:** proportion of predicted artifacts that are relevant according to the reference set.
- **Recall:** proportion of expected artifacts that were successfully identified.
- **F1 score:** harmonic mean of precision and recall.

These metrics measure agreement with the project's available ground-truth data. They should not be interpreted as proof of production readiness or engineering safety.

## Security and data considerations

- Keep API keys and credentials in local environment variables or a secrets manager.
- Do not upload confidential, proprietary, personal, or customer engineering data to a public repository or external AI service without authorization.
- Review uploaded documents and generated reports before sharing them.
- Treat impact and risk outputs as decision support; require engineering review before acting on them.

## About SUNIST.AI

**SUNIST.AI** is the parent brand behind this project and an emerging AI-first technology venture focused on building intelligent products and systems.

TraceWise AI is one project in the SUNIST.AI ecosystem.

## Current scope and future improvements

Potential next steps for the project:

- Add persistent analysis history and version comparisons.
- Expand and validate the ground-truth dataset.
- Add automated regression tests for the complete analysis workflow.
- Add configurable integrations with issue-tracking systems.
- Improve deployment, observability, and access controls for team use.

## Acknowledgements

Built for **LTTS Global OpenHack 2026**.

---

**TraceWise AI · A SUNIST.AI product**

Building intelligent systems for the future.

If you find the project useful, consider starring the repository.