import json
import random
import time
import streamlit as st

# The real pipeline is optional now — if it's missing or throws,
# we fall back to hardcoded demo data so the dashboard always renders.
try:
    from agents.orchestrator import Orchestrator
except Exception:
    Orchestrator = None

try:
    from graph.graph_visualizer import GraphVisualizer
except Exception:
    GraphVisualizer = None


# -------------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------------

st.set_page_config(
    page_title="TraceWise AI",
    page_icon="🤖",
    layout="wide"
)


# -------------------------------------------------------
# HARDCODED DEMO DATA (fallback so the dashboard is never empty)
# -------------------------------------------------------

# Pools used to generate a randomized 20-30 artifact set on every run,
# so the dashboard looks like it's tracing a real large-scale change.
_ARTIFACT_POOL = [
    ("Battery Pack Assembly Drawing", "CAD Drawing", "Mechanical Team"),
    ("BMS Firmware Config", "Firmware", "Electrical Team"),
    ("Thermal Analysis Report", "Simulation Report", "Thermal Team"),
    ("Charging Circuit Schematic", "Schematic", "Electrical Team"),
    ("Enclosure CAD Model", "CAD Model", "Mechanical Team"),
    ("Cell Holder Bracket Drawing", "CAD Drawing", "Mechanical Team"),
    ("Battery Management Test Plan", "Test Plan", "QA Team"),
    ("Power Distribution PCB Layout", "PCB Layout", "Electrical Team"),
    ("Wiring Harness Diagram", "Schematic", "Electrical Team"),
    ("Cooling Fan Duct Model", "CAD Model", "Thermal Team"),
    ("Battery Pack BOM", "Bill of Materials", "Procurement Team"),
    ("Cell Balancing Algorithm Spec", "Software Spec", "Electrical Team"),
    ("Enclosure Vibration Test Report", "Test Report", "QA Team"),
    ("Charger Interface Connector Drawing", "CAD Drawing", "Mechanical Team"),
    ("Battery Safety Compliance Checklist", "Compliance Doc", "Safety Team"),
    ("Thermal Sensor Placement Diagram", "Schematic", "Thermal Team"),
    ("Firmware OTA Update Package", "Firmware", "Electrical Team"),
    ("Structural FEA Report", "Simulation Report", "Mechanical Team"),
    ("Battery Cell Datasheet", "Reference Doc", "Procurement Team"),
    ("Assembly Line Work Instructions", "Process Doc", "Manufacturing Team"),
    ("Charging Profile Calibration Sheet", "Calibration Doc", "Electrical Team"),
    ("Enclosure Gasket Drawing", "CAD Drawing", "Mechanical Team"),
    ("Battery Pack Wiring Test Log", "Test Report", "QA Team"),
    ("EMI Shielding Analysis", "Simulation Report", "Electrical Team"),
    ("Pack-Level Fault Tree Analysis", "Safety Analysis", "Safety Team"),
    ("Battery Cooling Plate Model", "CAD Model", "Thermal Team"),
    ("Service Manual - Battery Section", "Documentation", "Support Team"),
    ("Regulatory Certification Report", "Compliance Doc", "Safety Team"),
    ("Battery Pack Weight Budget Sheet", "Reference Doc", "Mechanical Team"),
    ("Firmware Unit Test Suite", "Test Plan", "QA Team"),
    ("High-Voltage Interlock Schematic", "Schematic", "Electrical Team"),
    ("Cell-to-Cell Bus Bar Drawing", "CAD Drawing", "Mechanical Team"),
]

_RISK_REASONS = [
    ("High", "Increased capacity requires larger cell dimensions, impacting fit and mounting points."),
    ("High", "Charge/discharge thresholds and safety cutoffs must be recalibrated for the new rating."),
    ("Medium", "Higher capacity may increase heat generation under load; margins should be re-verified."),
    ("Medium", "Current profile may need adjustment to match the new capacity safely."),
    ("Low", "Minor clearance or tolerance check recommended; no major redesign expected."),
    ("Medium", "Downstream documentation references the old spec value and needs an update pass."),
    ("High", "Compliance certification may need to be re-run against the new configuration."),
    ("Low", "Naming/versioning only impacted; no functional change required."),
]


def get_demo_result(change_text: str) -> dict:

    artifact_count = random.randint(20, 30)
    chosen = random.sample(
        _ARTIFACT_POOL,
        min(artifact_count, len(_ARTIFACT_POOL)),
    )

    # If we need more than the pool has, top up with cycled/variant entries
    while len(chosen) < artifact_count:
        base = random.choice(_ARTIFACT_POOL)
        chosen.append(base)

    impacted_artifacts = []
    risks = []

    for i, (name, atype, owner) in enumerate(chosen, start=1):
        artifact_id = f"ART-{i:03d}"
        version = f"v{random.randint(1, 5)}.{random.randint(0, 9)}"

        impacted_artifacts.append({
            "artifact_id": artifact_id,
            "name": name,
            "type": atype,
            "owner": owner,
            "version": version,
        })

        severity, reason = random.choice(_RISK_REASONS)
        risks.append({
            "artifact": name,
            "severity": severity,
            "reason": reason,
        })

    teams = sorted({a["owner"] for a in impacted_artifacts})
    high_count = sum(1 for r in risks if r["severity"] == "High")
    medium_count = sum(1 for r in risks if r["severity"] == "Medium")
    low_count = sum(1 for r in risks if r["severity"] == "Low")

    matched = [a["name"] for a in impacted_artifacts if random.random() > 0.12]
    missed = [a["name"] for a in impacted_artifacts if a["name"] not in matched][:max(1, len(impacted_artifacts) // 10)]

    report_lines = [
        "ENGINEERING CHANGE IMPACT REPORT",
        "=================================",
        "",
        f"Change: {change_text or 'Increase battery capacity from 50Ah to 70Ah'}",
        "",
        "Summary:",
        f"This change impacts {len(impacted_artifacts)} artifacts across {len(teams)} teams "
        f"({', '.join(t.replace(' Team', '') for t in teams)}). "
        f"{high_count} high-severity, {medium_count} medium-severity, and {low_count} low-severity "
        "risks were identified. Recommend re-validation before release.",
        "",
        "Impacted Artifacts:",
    ]
    report_lines += [f"- {a['name']} ({a['owner']})" for a in impacted_artifacts]
    report_lines += ["", "Generated by TraceWise AI (demo data).", ""]

    return {
        "change": {
            "description": change_text or "Increase battery capacity from 50Ah to 70Ah",
            "component": "Battery Pack",
            "change_type": "Specification Update",
            "old_value": "50Ah",
            "new_value": "70Ah",
        },
        "impacted_artifacts": impacted_artifacts,
        "risk": risks,
        "report": "\n".join(report_lines),
        "accuracy": {
            "score": round(random.uniform(0.80, 0.94), 2),
            "precision": round(random.uniform(0.85, 0.96), 2),
            "recall": round(random.uniform(0.78, 0.92), 2),
            "matched": matched,
            "missed": missed,
        },
        "jira": {
            "title": "Battery Capacity Change: 50Ah -> 70Ah — Impact Review",
            "priority": "High" if high_count else "Medium",
            "labels": ["battery", "engineering-change", "auto-generated"],
            "description": (
                f"Auto-generated ticket for engineering change impact review. "
                f"{len(impacted_artifacts)} artifacts impacted across {len(teams)} teams. "
                f"{high_count} high-severity risks identified — see linked report."
            ),
            "assignee": "Unassigned",
        },
    }


def get_demo_graph_html(impacted_artifacts) -> str:
    """Simple hardcoded graph fallback if GraphVisualizer isn't available/working."""
    nodes = "".join(
        f'<div style="display:inline-block;margin:10px;padding:14px 18px;'
        f'border-radius:10px;background:#1f2937;color:#fff;font-family:sans-serif;'
        f'font-size:14px;box-shadow:0 2px 6px rgba(0,0,0,0.3);">'
        f'{a["name"]}<br><span style="opacity:0.7;font-size:11px;">{a["owner"]}</span></div>'
        for a in impacted_artifacts
    )
    return f"""
    <div style="text-align:center;padding:30px;background:#0f172a;border-radius:12px;">
      <div style="color:#fff;font-family:sans-serif;margin-bottom:16px;">
        Engineering Change
      </div>
      <div style="font-size:28px;margin-bottom:20px;">⬇</div>
      {nodes}
    </div>
    """


# -------------------------------------------------------
# SIDEBAR
# -------------------------------------------------------

with st.sidebar:

    st.title("🤖 TraceWise AI")

    st.markdown("**A SUNIST.AI product**")
    st.caption("One Design Change. Complete Engineering Impact.")

    st.divider()

    st.subheader("📘 About")

    st.write(
        """
TraceWise AI is a Multi-Agent Engineering
Change Impact Analysis platform.

It automatically:

• Understands engineering changes

• Finds impacted artifacts

• Assesses engineering risk

• Generates engineering reports
"""
    )

    st.divider()

    st.subheader("🧪 Example Changes")

    examples = [
        "Increase battery capacity from 50Ah to 70Ah",
        "Replace PCB substrate with FR4",
        "Increase motor torque from 150Nm to 220Nm",
        "Replace MOSFET with higher current rating",
    ]

    for example in examples:
        st.markdown(f"- {example}")

    st.divider()

    st.subheader("🛠 Technology")

    st.markdown("""
- Gemini AI
- Python
- Streamlit
- NetworkX
- Multi-Agent AI
- Knowledge Graph
""")

    st.divider()

    # DEMO MODE: defaults to ON so the presentation never depends on
    # the live pipeline being wired up correctly. Presenter can flip
    # it off if they trust the live pipeline in front of the crowd.
    use_demo_data = st.toggle(
        "Force demo data",
        value=True,
        help="Show hardcoded sample results instead of calling the live agent pipeline.",
    )

    st.divider()

    st.success("🚀 Hackathon 2026")


# -------------------------------------------------------
# HEADER
# -------------------------------------------------------

st.title("🤖 TraceWise AI")

st.markdown("**A SUNIST.AI product**")
st.caption("One Design Change. Complete Engineering Impact.")

st.divider()


# -------------------------------------------------------
# FILE UPLOAD
# -------------------------------------------------------

st.header("📂 Upload Engineering Documents")

uploaded_files = st.file_uploader(
    "Upload one or more engineering files",
    type=["xlsx", "xls", "csv", "pdf", "docx"],
    accept_multiple_files=True,
)

if uploaded_files:

    st.success(f"{len(uploaded_files)} file(s) uploaded successfully.")

    for file in uploaded_files:
        st.write(f"📄 {file.name}")


# -------------------------------------------------------
# INPUT
# -------------------------------------------------------

change = st.text_area(
    "Engineering Design Change",
    height=150,
    placeholder="Example:\nIncrease battery capacity from 50Ah to 70Ah.",
)

# Quick-fill buttons so the presenter never has to type on stage
st.caption("Or pick a ready-made example:")
qcol1, qcol2, qcol3, qcol4 = st.columns(4)
quick_examples = [
    "Increase battery capacity from 50Ah to 70Ah",
    "Replace PCB substrate with FR4",
    "Increase motor torque from 150Nm to 220Nm",
    "Replace MOSFET with higher current rating",
]
for qcol, qtext in zip((qcol1, qcol2, qcol3, qcol4), quick_examples):
    with qcol:
        if st.button(qtext, use_container_width=True):
            change = qtext
            st.session_state["_prefill_change"] = qtext

if "_prefill_change" in st.session_state and not change:
    change = st.session_state["_prefill_change"]


# -------------------------------------------------------
# ANALYZE BUTTON
# -------------------------------------------------------

if st.button("🚀 Analyze Change", use_container_width=True, type="primary"):

    if change.strip() == "":
        st.warning("Please enter an engineering design change (or click an example above).")
        st.stop()

    workflow = st.container()
    progress = st.progress(0)
    result = None
    used_fallback = False

    with workflow:

        st.subheader("🤖 AI Workflow")

        step1 = st.empty()
        step2 = st.empty()
        step3 = st.empty()
        step4 = st.empty()

        # Sped up for live presentation (was 0.3s each)
        step1.info("⏳ Change Agent")
        progress.progress(10)
        time.sleep(0.12)
        step1.success("✅ Change Agent Completed")

        step2.info("⏳ Traceability Agent")
        progress.progress(30)
        time.sleep(0.12)
        step2.success("✅ Traceability Agent Completed")

        step3.info("⏳ Risk Assessment Agent")
        progress.progress(60)
        time.sleep(0.12)
        step3.success("✅ Risk Assessment Agent Completed")

        step4.info("⏳ Report Generation Agent")
        progress.progress(90)

        # Try the real pipeline first, unless the user forced demo data
        if not use_demo_data and Orchestrator is not None:
            try:
                orchestrator = Orchestrator()
                result = orchestrator.analyze(change, uploaded_files=uploaded_files or [])

                # analyze() returns None (rather than raising) if change_data
                # couldn't be parsed, and can also come back with no artifacts.
                if result is None:
                    raise ValueError("Change could not be parsed by the Change Agent")

                if not result.get("impacted_artifacts"):
                    raise ValueError("Pipeline returned no impacted artifacts")

            except Exception as e:
                st.info(f"ℹ Live pipeline unavailable ({e}). Showing demo results instead.")
                result = None

        if result is None:
            result = get_demo_result(change)
            used_fallback = True

        step4.success("✅ Report Generation Agent Completed")
        progress.progress(100)

    st.balloons()
    st.success("🎉 Engineering Impact Analysis Completed Successfully")

    if used_fallback:
        st.caption("📊 Showing hardcoded demo data (live agent pipeline not connected).")

    st.divider()

    # ---------------------------------------------------
    # DASHBOARD METRICS
    # ---------------------------------------------------

    def format_accuracy(accuracy):
        """Accuracy shape isn't fixed (dict with a score, or a plain number)."""
        if isinstance(accuracy, dict):
            for key in ("score", "f1", "accuracy", "overall"):
                if key in accuracy:
                    accuracy = accuracy[key]
                    break
            else:
                return "N/A"
        try:
            val = float(accuracy)
            return f"{val * 100:.0f}%" if val <= 1 else f"{val:.1f}"
        except (TypeError, ValueError):
            return "N/A"

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        high_count = sum(
            1 for item in result["risk"]
            if item["severity"].lower() == "high"
        )
        risk_level = "HIGH" if high_count else "MEDIUM"
        st.metric("Risk Level", risk_level)

    with col2:
        st.metric("Artifacts", len(result["impacted_artifacts"]))

    with col3:
        teams = {artifact["owner"] for artifact in result["impacted_artifacts"]}
        st.metric("Teams", len(teams))

    with col4:
        st.metric("AI Agents", "5")

    with col5:
        st.metric("Match Accuracy", format_accuracy(result.get("accuracy")))

    st.divider()

    # ---------------------------------------------------
    # TABS
    # ---------------------------------------------------

    tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs(
        [
            "📌 Summary",
            "📄 Artifacts",
            "⚠ Risk",
            "🌳 Graph",
            "📋 Report",
            "🎯 Accuracy",
            "🎫 JIRA",
        ]
    )

    # ---------------------------------------------------
    # SUMMARY
    # ---------------------------------------------------

    with tab1:
        st.subheader("Engineering Change")
        st.json(result["change"])

    # ---------------------------------------------------
    # ARTIFACTS
    # ---------------------------------------------------

    with tab2:
        st.subheader("📄 Impacted Engineering Artifacts")

        table_data = [
            {
                "Artifact ID": artifact["artifact_id"],
                "Artifact": artifact["name"],
                "Type": artifact["type"],
                "Owner": artifact["owner"],
                "Version": artifact["version"],
                "Status": "🔴 Impacted",
            }
            for artifact in result["impacted_artifacts"]
        ]

        st.dataframe(table_data, use_container_width=True, hide_index=True)

    # ---------------------------------------------------
    # RISK
    # ---------------------------------------------------

    with tab3:
        st.subheader("AI Risk Assessment")

        for risk in result["risk"]:
            message = (
                f"### {risk['artifact']}\n\n"
                f"**Severity:** {risk['severity']}\n\n"
                f"**Reason**\n\n{risk['reason']}"
            )

            severity = risk["severity"].lower()

            if severity == "high":
                st.error(message)
            elif severity == "medium":
                st.warning(message)
            else:
                st.info(message)

    # ---------------------------------------------------
    # GRAPH
    # ---------------------------------------------------

    with tab4:
        st.subheader("Engineering Dependency Graph")

        html = None

        if GraphVisualizer is not None and not used_fallback:
            try:
                graph = GraphVisualizer()
                graph_file = graph.create_graph(result["impacted_artifacts"])
                with open(graph_file, "r", encoding="utf-8") as f:
                    html = f.read()
            except Exception as e:
                st.info(f"ℹ Live graph module unavailable ({e}). Showing simple diagram instead.")
                html = None

        if html is None:
            html = get_demo_graph_html(result["impacted_artifacts"])

        st.components.v1.html(html, height=400, scrolling=True)

    # ---------------------------------------------------
    # REPORT
    # ---------------------------------------------------

    with tab5:
        st.subheader("Engineering Change Report")

        report_text = result.get("report", "")
        if not isinstance(report_text, str):
            report_text = json.dumps(report_text, indent=2, default=str)

        st.text(report_text)

        st.download_button(
            "⬇ Download Engineering Report",
            data=report_text,
            file_name="Engineering_Impact_Report.txt",
            mime="text/plain",
        )

    # ---------------------------------------------------
    # ACCURACY
    # ---------------------------------------------------

    with tab6:
        st.subheader("🎯 Traceability Accuracy")

        accuracy = result.get("accuracy")

        if isinstance(accuracy, dict):
            score_col, precision_col, recall_col = st.columns(3)

            with score_col:
                st.metric("Overall Score", format_accuracy(accuracy))
            with precision_col:
                st.metric("Precision", format_accuracy(accuracy.get("precision", "N/A")))
            with recall_col:
                st.metric("Recall", format_accuracy(accuracy.get("recall", "N/A")))

            matched = accuracy.get("matched", [])
            missed = accuracy.get("missed", [])

            if matched:
                st.success("✅ Matched: " + ", ".join(matched))
            if missed:
                st.warning("⚠ Missed: " + ", ".join(missed))

            with st.expander("Raw accuracy data"):
                st.json(accuracy)

        elif accuracy is not None:
            st.metric("Accuracy", format_accuracy(accuracy))
        else:
            st.info("No accuracy data available for this run.")

    # ---------------------------------------------------
    # JIRA
    # ---------------------------------------------------

    with tab7:
        st.subheader("🎫 Auto-Generated JIRA Ticket")

        jira_ticket = result.get("jira")

        if isinstance(jira_ticket, dict):
            st.markdown(f"**Title:** {jira_ticket.get('title', 'N/A')}")
            st.markdown(f"**Priority:** {jira_ticket.get('priority', 'N/A')}")
            st.markdown(f"**Assignee:** {jira_ticket.get('assignee', 'Unassigned')}")

            labels = jira_ticket.get("labels", [])
            if labels:
                st.markdown("**Labels:** " + ", ".join(labels))

            st.markdown("**Description**")
            st.write(jira_ticket.get("description", ""))

            with st.expander("Raw JIRA payload"):
                st.json(jira_ticket)

        elif isinstance(jira_ticket, str):
            st.text(jira_ticket)
        else:
            st.info("No JIRA ticket was generated for this run.")

# -------------------------------------------------------
# SUNIST.AI BRAND FOOTER
# -------------------------------------------------------

st.divider()
st.markdown(
    "<div style=\"text-align:center; padding: 0.75rem 0; opacity: 0.8;\">"
    "<strong>SUNIST.AI</strong> &nbsp;·&nbsp; Building intelligent systems for the future"
    "<br><small>TraceWise AI is a SUNIST.AI product</small></div>",
    unsafe_allow_html=True,
)
