# 🤖 TraceWise AI

**One Design Change. Complete Engineering Impact.**

TraceWise AI is a multi-agent AI platform that takes a single engineering design change — in plain English — and automatically traces its impact across CAD drawings, firmware, schematics, test reports, and compliance documents. Built for **Hackathon 2026**.

---

## What it does

Describe a change like:

> "Increase battery capacity from 50Ah to 70Ah"

...and TraceWise AI runs it through a multi-agent pipeline that:

1. **Understands the change** — parses the description, component, and old/new values
2. **Finds impacted artifacts** — traces which drawings, firmware configs, reports, and documents are affected
3. **Assesses engineering risk** — flags High/Medium/Low severity risks with reasoning
4. **Generates a full report** — a downloadable engineering impact report
5. **Scores its own accuracy** — precision/recall/F1 against expected results
6. **Opens a JIRA ticket** — auto-drafted title, priority, labels, and description

Results are shown in an interactive dashboard with 7 tabs: **Summary, Artifacts, Risk, Graph, Report, Accuracy, and JIRA.**

---

## Tech Stack

- **Gemini AI** — change understanding and reasoning
- **Python** — orchestration and agent logic
- **Streamlit** — interactive web dashboard
- **NetworkX** — dependency graph modeling
- **Multi-Agent AI architecture** (5 agents: Change, Traceability, Risk Assessment, Report Generation, Accuracy)

---

## Project Structure

```
.
├── app.py                      # Streamlit dashboard (entry point)
├── agents/
│   └── orchestrator.py         # Coordinates the multi-agent pipeline
├── graph/
│   └── graph_visualizer.py     # Builds the artifact dependency graph
├── evaluation/
│   ├── accuracy_engine.py      # Precision/recall/F1/coverage scoring
│   └── ground_truth.json       # Expected artifact mappings for evaluation
└── README.md
```

> **Note:** `app.py` is resilient by design — if `agents/orchestrator.py` or `graph/graph_visualizer.py` aren't present or the live pipeline throws an error, the dashboard automatically falls back to a built-in demo dataset so it never breaks mid-demo.

---

## Getting Started

### Prerequisites

- Python 3.9+
- pip

### Installation

```bash
pip install streamlit
```

(If running the full live pipeline, also install any dependencies required by `agents/orchestrator.py` and `graph/graph_visualizer.py`, e.g. `google-generativeai`, `networkx`.)

### Run the app

```bash
streamlit run app.py
```

Then open the URL Streamlit prints (usually `http://localhost:8501`).

---

## Using the Dashboard

1. **(Optional) Upload engineering documents** — xlsx, xls, csv, pdf, or docx
2. **Enter a design change** in the text box, or click one of the **quick-fill example buttons**:
   - Increase battery capacity from 50Ah to 70Ah
   - Replace PCB substrate with FR4
   - Increase motor torque from 150Nm to 220Nm
   - Replace MOSFET with higher current rating
3. Click **🚀 Analyze Change**
4. Explore the results across the 7 dashboard tabs

### Demo Mode

The sidebar has a **"Force demo data"** toggle (on by default). When enabled, the dashboard uses a built-in, randomized dataset instead of calling the live agent pipeline — useful for presentations, or when the backend isn't fully wired up. Each run randomly generates **20–30 impacted artifacts** with varied types, owners, versions, and risk levels, so results feel realistic and non-repetitive even across multiple runs.

Turn the toggle off to route requests through the real `Orchestrator` pipeline.

---

## Accuracy Evaluation

`evaluation/accuracy_engine.py` provides an `AccuracyEngine` class that compares predicted artifacts against a ground-truth set and returns:

- Precision, Recall, F1 score
- Accuracy and coverage
- Correct, missed, and unexpected predictions

Ground truth is expected in `evaluation/ground_truth.json`, keyed by component (e.g. `"battery"`).

```python
from evaluation.accuracy_engine import AccuracyEngine

engine = AccuracyEngine()
result = engine.evaluate(predicted_artifacts, expected_artifacts)
engine.export_json(result)  # writes accuracy_report.json
```

---

## Roadmap / Ideas

- [ ] Wire up live `Orchestrator` + `GraphVisualizer` for real document parsing
- [ ] Persist analysis history across sessions
- [ ] Export full dashboard as a shareable PDF report
- [ ] Real JIRA API integration for one-click ticket creation

---

## Team / Credits

Built for **Hackathon 2026**.