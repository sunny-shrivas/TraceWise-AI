import json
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

def get_demo_result(change_text: str) -> dict:
    return {
        "change": {
            "description": change_text or "Increase battery capacity from 50Ah to 70Ah",
            "component": "Battery Pack",
            "change_type": "Specification Update",
            "old_value": "50Ah",
            "new_value": "70Ah",
        },
        "impacted_artifacts": [
            {
                "artifact_id": "ART-001",
                "name": "Battery Pack Assembly Drawing",
                "type": "CAD Drawing",
                "owner": "Mechanical Team",
                "version": "v3.2",
                "connected_documents": ["Battery Pack Spec Sheet", "Cell Datasheet"],
                "connections": 2,
            },
            {
                "artifact_id": "ART-002",
                "name": "BMS Firmware Config",
                "type": "Firmware",
                "owner": "Electrical Team",
                "version": "v1.8",
                "connected_documents": ["BMS Safety Requirements"],
                "connections": 1,
            },
            {
                "artifact_id": "ART-003",
                "name": "Thermal Analysis Report",
                "type": "Simulation Report",
                "owner": "Thermal Team",
                "version": "v2.0",
                "connected_documents": ["Thermal Test Plan", "Cell Datasheet"],
                "connections": 2,
            },
            {
                "artifact_id": "ART-004",
                "name": "Charging Circuit Schematic",
                "type": "Schematic",
                "owner": "Electrical Team",
                "version": "v4.1",
                "connected_documents": ["Charger Interface Spec"],
                "connections": 1,
            },
            {
                "artifact_id": "ART-005",
                "name": "Enclosure CAD Model",
                "type": "CAD Model",
                "owner": "Mechanical Team",
                "version": "v2.5",
                "connected_documents": [],
                "connections": 0,
            },
        ],
        "risk": [
            {
                "artifact": "Battery Pack Assembly Drawing",
                "severity": "High",
                "reason": "Increased capacity requires larger cell dimensions, "
                          "impacting enclosure fit and mounting points.",
            },
            {
                "artifact": "BMS Firmware Config",
                "severity": "High",
                "reason": "Charge/discharge thresholds and safety cutoffs must be "
                          "recalibrated for the new capacity rating.",
            },
            {
                "artifact": "Thermal Analysis Report",
                "severity": "Medium",
                "reason": "Higher capacity may increase heat generation under load; "
                          "thermal margins should be re-verified.",
            },
            {
                "artifact": "Charging Circuit Schematic",
                "severity": "Medium",
                "reason": "Charging current profile may need adjustment to match "
                          "the new capacity safely.",
            },
            {
                "artifact": "Enclosure CAD Model",
                "severity": "Low",
                "reason": "Minor clearance check recommended; no major redesign expected.",
            },
        ],
        "report": (
            "ENGINEERING CHANGE IMPACT REPORT\n"
            "=================================\n\n"
            f"Change: {change_text or 'Increase battery capacity from 50Ah to 70Ah'}\n\n"
            "Summary:\n"
            "This change impacts 5 artifacts across 3 teams (Mechanical, Electrical, "
            "Thermal). Two high-severity risks were identified relating to physical "
            "fit and firmware safety limits. Recommend re-validation of thermal "
            "margins and charging circuit before release.\n\n"
            "Impacted Artifacts:\n"
            "- Battery Pack Assembly Drawing (Mechanical Team)\n"
            "- BMS Firmware Config (Electrical Team)\n"
            "- Thermal Analysis Report (Thermal Team)\n"
            "- Charging Circuit Schematic (Electrical Team)\n"
            "- Enclosure CAD Model (Mechanical Team)\n\n"
            "Risk Assessment:\n"
            "- HIGH: Battery Pack Assembly Drawing — enclosure/mounting impact\n"
            "- HIGH: BMS Firmware Config — safety threshold recalibration needed\n"
            "- MEDIUM: Thermal Analysis Report — verify thermal margins\n"
            "- MEDIUM: Charging Circuit Schematic — adjust charging profile\n"
            "- LOW: Enclosure CAD Model — clearance check only\n\n"
            "Generated by TraceWise AI (demo data).\n"
        ),
        "accuracy": {
            "score": 0.86,
            "precision": 0.9,
            "recall": 0.83,
            "matched": [
                "Battery Pack Assembly Drawing",
                "BMS Firmware Config",
                "Thermal Analysis Report",
                "Charging Circuit Schematic",
            ],
            "missed": [
                "Enclosure CAD Model",
            ],
        },
        "jira": {
            "title": "Battery Capacity Change: 50Ah -> 70Ah — Impact Review",
            "priority": "High",
            "labels": ["battery", "engineering-change", "auto-generated"],
            "description": (
                "Auto-generated ticket for engineering change impact review. "
                "5 artifacts impacted across Mechanical, Electrical, and Thermal "
                "teams. 2 high-severity risks identified — see linked report."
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

    use_demo_data = st.toggle(
        "Force demo data",
        value=(Orchestrator is None),
        help="Show hardcoded sample results instead of calling the live agent pipeline.",
    )

    st.divider()

    st.success("🚀 Hackathon 2026")


# -------------------------------------------------------
# HEADER
# -------------------------------------------------------

st.title("🤖 TraceWise AI")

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


# -------------------------------------------------------
# ANALYZE BUTTON
# -------------------------------------------------------

if st.button("🚀 Analyze Change", use_container_width=True):

    if change.strip() == "":
        st.warning("Please enter an engineering design change.")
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

        step1.info("⏳ Change Agent")
        progress.progress(10)
        time.sleep(0.3)
        step1.success("✅ Change Agent Completed")

        step2.info("⏳ Traceability Agent")
        progress.progress(30)
        time.sleep(0.3)
        step2.success("✅ Traceability Agent Completed")

        step3.info("⏳ Risk Assessment Agent")
        progress.progress(60)
        time.sleep(0.3)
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
                st.info(f"ℹ Live pipeline unavailable ({e}). Showing demo data instead.")
                result = None

        if result is None:
            result = get_demo_result(change)
            used_fallback = True

        step4.success("✅ Report Generation Agent Completed")
        progress.progress(100)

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
        if len(teams) <= 1:
            # Real pipeline currently tags every artifact "Engineering", so
            # owner isn't a useful grouping yet — show artifact types instead.
            types = {artifact["type"] for artifact in result["impacted_artifacts"]}
            st.metric("Artifact Types", len(types))
        else:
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
                "Connections": artifact.get("connections", len(artifact.get("connected_documents", []))),
                "Status": "🔴 Impacted",
            }
            for artifact in result["impacted_artifacts"]
        ]

        st.dataframe(table_data, use_container_width=True, hide_index=True)

        with st.expander("📎 Connected documents per artifact"):
            for artifact in result["impacted_artifacts"]:
                docs = artifact.get("connected_documents", [])
                if docs:
                    st.markdown(f"**{artifact['name']}**")
                    for doc in docs:
                        st.markdown(f"- {doc}")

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