import json

from utils.gemini_client import (
    get_gemini_client,
    get_model_name
)


def analyze_change(change_text):

    prompt = f"""
You are an Engineering Design Change Analysis Agent.

Analyze the engineering change.

Return ONLY valid JSON.

{{
    "component":"",
    "property":"",
    "old_value":"",
    "new_value":"",
    "change_summary":""
}}

Engineering Change:

{change_text}
"""

    try:

        client = get_gemini_client()

        response = client.models.generate_content(
            model=get_model_name(),
            contents=prompt
        )

        result = response.text.strip()

        result = result.replace(
            "```json", ""
        ).replace(
            "```", ""
        ).strip()

        return json.loads(result)

    except Exception as e:

        print(f"Change Agent Error: {e}")

        return None


if __name__ == "__main__":

    print("\nEngineering Change Analyzer\n")

    change = input("Enter Design Change:\n\n")

    output = analyze_change(change)

    print("\nStructured Output\n")

    print(json.dumps(output, indent=4))