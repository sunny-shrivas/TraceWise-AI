from datetime import datetime


class ReportAgent:

    def generate_report(
        self,
        change,
        artifacts,
        risks,
        uploaded_files=None,
        accuracy=None
    ):

        if uploaded_files is None:
            uploaded_files = []

        report = []

        report.append("=" * 80)
        report.append("TRACEWISE AI - ENGINEERING CHANGE IMPACT REPORT")
        report.append("=" * 80)

        report.append("")
        report.append(f"Generated On : {datetime.now()}")
        report.append("")

        # -------------------------------------------------
        # Executive Summary
        # -------------------------------------------------

        report.append("EXECUTIVE SUMMARY")
        report.append("-" * 80)

        report.append(
            f"Engineering change detected in '{change['component']}'."
        )

        report.append(
            f"{len(artifacts)} engineering artifacts were identified as impacted."
        )

        report.append(
            f"{len(risks)} engineering risks were evaluated."
        )

        report.append("")

        # -------------------------------------------------
        # Change Summary
        # -------------------------------------------------

        report.append("CHANGE SUMMARY")
        report.append("-" * 80)

        report.append(f"Component : {change['component']}")
        report.append(f"Property  : {change['property']}")
        report.append(f"Old Value : {change['old_value']}")
        report.append(f"New Value : {change['new_value']}")

        report.append("")
        report.append("CHANGE DESCRIPTION")
        report.append("-" * 80)

        report.append(change["change_summary"])

        report.append("")

        # -------------------------------------------------
        # Impacted Artifacts
        # -------------------------------------------------

        report.append("IMPACTED ENGINEERING ARTIFACTS")
        report.append("-" * 80)

        if artifacts:

            for artifact in artifacts:

                report.append(
                    f"- {artifact['artifact_id']} | "
                    f"{artifact['name']} | "
                    f"{artifact['type']}"
                )

        else:

            report.append("No impacted artifacts detected.")

        report.append("")

        # -------------------------------------------------
        # Risk Assessment
        # -------------------------------------------------

        report.append("AI RISK ASSESSMENT")
        report.append("-" * 80)

        if risks:

            for risk in risks:

                report.append(
f"""
Artifact : {risk['artifact']}

Severity : {risk['severity']}

Reason   : {risk['reason']}
"""
                )

        else:

            report.append("No engineering risks detected.")

        report.append("")

        # -------------------------------------------------
        # Uploaded Documents
        # -------------------------------------------------

        report.append("UPLOADED ENGINEERING DOCUMENTS")
        report.append("-" * 80)

        if uploaded_files:

            for file in uploaded_files:

                report.append(
                    f"- {file.get('filename')} "
                    f"({file.get('extension')}, "
                    f"{file.get('size_kb')} KB)"
                )

        else:

            report.append(
                "No engineering documents uploaded."
            )

        report.append("")

        # -------------------------------------------------
        # Dataset Summary
        # -------------------------------------------------

        report.append("DATA SOURCES USED")
        report.append("-" * 80)

        report.append("✓ Enterprise Knowledge Graph")
        report.append("✓ Engineering Excel Dataset")
        report.append("✓ Version History")
        report.append("✓ Engineering Change Requests")
        report.append("✓ AI Multi-Agent Workflow")

        report.append("")

        # -------------------------------------------------
        # Accuracy
        # -------------------------------------------------

        if accuracy:

            report.append("AI ACCURACY SUMMARY")
            report.append("-" * 80)

            report.append(
                f"Accuracy   : {accuracy['accuracy']} %"
            )

            report.append(
                f"Precision  : {accuracy['precision']} %"
            )

            report.append(
                f"Recall     : {accuracy['recall']} %"
            )

            report.append(
                f"F1 Score   : {accuracy['f1_score']} %"
            )

            report.append(
                f"Coverage   : {accuracy['coverage']} %"
            )

            report.append("")

        # -------------------------------------------------
        # Recommendation
        # -------------------------------------------------

        report.append("ENGINEERING RECOMMENDATION")
        report.append("-" * 80)

        report.append(
            "Engineering review is recommended before approving this design change."
        )

        report.append("")
        report.append("Recommended Teams")

        report.append("- Mechanical Engineering")
        report.append("- Electrical Engineering")
        report.append("- Hardware Team")
        report.append("- QA Team")
        report.append("- Documentation Team")

        report.append("")
        report.append("=" * 80)

        return "\n".join(report)