import json

class JiraAgent:
    def generate_ticket(self, change, artifacts, risks):
        # Determine priority
        priority = "Medium"
        for risk in risks:
            if risk["severity"].lower() == "high":
                priority = "High"
                break

        # Determine assignee
        owners = {}
        for artifact in artifacts:
            owner = artifact.get("owner", "Unknown")
            owners[owner] = owners.get(owner, 0) + 1

        # FIX: Guard clause to handle empty owners
        if owners:
            assignee = max(owners, key=owners.get)
        else:
            assignee = "Engineering Lead"  # Default fallback

        affected = []
        for artifact in artifacts:
            affected.append(
                {
                    "artifact_id": artifact["artifact_id"],
                    "name": artifact["name"],
                    "type": artifact["type"]
                }
            )

        description = f"""
Engineering Change

Component : {change.get('component', 'N/A')}
Property : {change.get('property', 'N/A')}
Old Value : {change.get('old_value', 'N/A')}
New Value : {change.get('new_value', 'N/A')}

Change Summary
{change.get('change_summary', 'No summary provided.')}

Engineering review is recommended.
"""

        ticket = {
            "project": "TRACE",
            "issue_type": "Task",
            "priority": priority,
            "status": "READY TO PUSH",
            "summary": f"{change.get('component', 'System')} Change Impact Analysis",
            "assignee": assignee,
            "labels": [
                "TraceWiseAI",
                change.get("component", "General")
            ],
            "affected_artifacts": affected,
            "description": description
        }

        return ticket