from agents.change_agent import analyze_change
from agents.traceability_agent import TraceabilityAgent
from agents.risk_agent import RiskAgent
from agents.report_agent import ReportAgent
from agents.jira_agent import JiraAgent
from evaluation.accuracy_engine import AccuracyEngine

import json


class Orchestrator:

    def __init__(self):

        self.traceability = TraceabilityAgent()
        self.risk = RiskAgent()
        self.report = ReportAgent()
        self.jira = JiraAgent()
        self.accuracy = AccuracyEngine()

    # ----------------------------------------------------
    # Normalize Gemini Component
    # ----------------------------------------------------

    def normalize_component(self, component):

        component = component.lower().strip()

        if any(x in component for x in [
            "battery",
            "cell",
            "pack",
            "bms"
        ]):
            return "Battery"

        elif any(x in component for x in [
            "thermal",
            "coolant",
            "cooling",
            "temperature"
        ]):
            return "Thermal"

        elif any(x in component for x in [
            "motor",
            "rotor",
            "stator"
        ]):
            return "Motor"

        elif any(x in component for x in [
            "inverter",
            "mosfet",
            "igbt",
            "dc bus"
        ]):
            return "Inverter"

        elif any(x in component for x in [
            "software",
            "firmware",
            "algorithm",
            "can"
        ]):
            return "Software"

        elif "hvil" in component:
            return "HVIL"

        elif any(x in component for x in [
            "supplier",
            "vendor"
        ]):
            return "Suppliers"

        elif any(x in component for x in [
            "communication",
            "ethernet",
            "lin",
            "uart",
            "spi"
        ]):
            return "Comms"

        return "Master"

    # ----------------------------------------------------
    # Main Workflow
    # ----------------------------------------------------

    def analyze(self, change_text, uploaded_files=None):

        if uploaded_files is None:
            uploaded_files = []

        # ----------------------------
        # Step 1 : Change Analysis
        # ----------------------------

        change_data = analyze_change(change_text)

        if change_data is None:
            return None

        # ----------------------------
        # Step 2 : Normalize Component
        # ----------------------------

        component = self.normalize_component(
            change_data.get("component", "")
        )

        # Update normalized value everywhere
        change_data["component"] = component

        # ----------------------------
        # Step 3 : Traceability
        # ----------------------------

        impacted = self.traceability.trace_impact(
            component
        )

        # ----------------------------
        # Step 4 : Risk Assessment
        # ----------------------------

        risks = self.risk.assess_risk(
            change_data,
            impacted
        )

        # ----------------------------
        # Step 5 : Accuracy
        # ----------------------------

        expected = []

        try:

            with open(
                "evaluation/ground_truth.json",
                "r",
                encoding="utf-8"
            ) as f:

                ground_truth = json.load(f)

            expected = ground_truth.get(
                component,
                ground_truth.get("Master", [])
            )

        except Exception as e:

            print("Ground Truth Error:", e)

        accuracy = self.accuracy.evaluate(
            impacted,
            expected
        )

        # ----------------------------
        # Step 6 : Report
        # ----------------------------

        report = self.report.generate_report(
            change_data,
            impacted,
            risks,
            uploaded_files=uploaded_files,
            accuracy=accuracy
        )

        # ----------------------------
        # Step 7 : JIRA
        # ----------------------------

        jira_ticket = self.jira.generate_ticket(
            change_data,
            impacted,
            risks
        )

        return {

            "change": change_data,

            "impacted_artifacts": impacted,

            "risk": risks,

            "accuracy": accuracy,

            "report": report,

            "jira": jira_ticket

        }