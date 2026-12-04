import json

from utils.gemini_client import (
    get_gemini_client,
    get_model_name
)


class RiskAgent:

    def assess_risk(self, change_data, impacted_artifacts):

        artifact_list = []
        MAX_ARTIFACTS = 20

        for artifact in impacted_artifacts[:MAX_ARTIFACTS]:
            artifact_list.append(
                f"{artifact['name']} ({artifact['type']})"
            )

        prompt = f"""
You are a Senior Engineering Change Impact Analyst.

A design change has occurred.

Change:

{json.dumps(change_data, indent=2)}

Impacted Engineering Artifacts:

{chr(10).join(artifact_list)}

For EACH artifact provide:

1. Artifact Name
2. Severity (Low, Medium, High)
3. Why it is impacted

Return ONLY valid JSON.

Example:

[
  {{
    "artifact":"Battery CAD Model",
    "severity":"High",
    "reason":"Battery dimensions may change because capacity increased."
  }}
]
"""

        try:

            client = get_gemini_client()

            response = client.models.generate_content(
                model=get_model_name(),
                contents=prompt
            )

            result = response.text

            result = result.replace("```json", "")
            result = result.replace("```", "")
            result = result.strip()

            start = result.find("[")
            end = result.rfind("]")

            if start != -1 and end != -1:
                result = result[start:end + 1]

            return json.loads(result)

        except Exception as e:

            print(f"Risk Agent Error: {e}")

            return []