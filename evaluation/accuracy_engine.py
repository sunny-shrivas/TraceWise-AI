import json
from datetime import datetime


class AccuracyEngine:
    """
    Engineering AI Accuracy Evaluation Engine
    """

    def __init__(self):
        pass

    # --------------------------------------------------------
    # Validate Inputs
    # --------------------------------------------------------

    def _validate_inputs(self, predicted_artifacts, expected_artifacts):

        if predicted_artifacts is None:
            predicted_artifacts = []

        if expected_artifacts is None:
            expected_artifacts = []

        if not isinstance(predicted_artifacts, list):
            raise TypeError(
                "predicted_artifacts must be a list."
            )

        if not isinstance(expected_artifacts, list):
            raise TypeError(
                "expected_artifacts must be a list."
            )

        return predicted_artifacts, expected_artifacts

    # --------------------------------------------------------
    # Extract Artifact IDs
    # --------------------------------------------------------

    def _extract_predicted_ids(self, predicted_artifacts):

        ids = set()

        for artifact in predicted_artifacts:

            if isinstance(artifact, dict):

                artifact_id = artifact.get("artifact_id")

                if artifact_id:
                    ids.add(str(artifact_id).strip())

            elif isinstance(artifact, str):

                ids.add(artifact.strip())

        return ids

    # --------------------------------------------------------
    # Main Evaluation
    # --------------------------------------------------------

    def evaluate(self, predicted_artifacts, expected_artifacts):

        predicted_artifacts, expected_artifacts = self._validate_inputs(
            predicted_artifacts,
            expected_artifacts
        )

        predicted_ids = self._extract_predicted_ids(
            predicted_artifacts
        )

        expected_ids = set(
            str(x).strip()
            for x in expected_artifacts
        )

        true_positive = len(
            predicted_ids.intersection(expected_ids)
        )

        false_positive = len(
            predicted_ids - expected_ids
        )

        false_negative = len(
            expected_ids - predicted_ids
        )

        precision = (
            true_positive /
            (true_positive + false_positive)
            if (true_positive + false_positive) > 0
            else 0
        )

        recall = (
            true_positive /
            (true_positive + false_negative)
            if (true_positive + false_negative) > 0
            else 0
        )

        f1_score = (
            2 * precision * recall /
            (precision + recall)
            if (precision + recall) > 0
            else 0
        )

        coverage = (
            len(predicted_ids) /
            len(expected_ids)
            if len(expected_ids) > 0
            else 0
        )

        total = true_positive + false_positive + false_negative

        accuracy = (
            true_positive / total
            if total > 0
            else 0
        )

        return {

            "timestamp": str(datetime.now()),

            "expected_count": len(expected_ids),

            "predicted_count": len(predicted_ids),

            "true_positive": true_positive,

            "false_positive": false_positive,

            "false_negative": false_negative,

            "precision": round(
                precision * 100,
                2
            ),

            "recall": round(
                recall * 100,
                2
            ),

            "f1_score": round(
                f1_score * 100,
                2
            ),

            "accuracy": round(
                accuracy * 100,
                2
            ),

            "coverage": round(
                coverage * 100,
                2
            ),

            "correct_predictions": sorted(
                list(
                    predicted_ids.intersection(expected_ids)
                )
            ),

            "missed_predictions": sorted(
                list(
                    expected_ids - predicted_ids
                )
            ),

            "unexpected_predictions": sorted(
                list(
                    predicted_ids - expected_ids
                )
            )

        }

    # --------------------------------------------------------
    # Export Report
    # --------------------------------------------------------

    def export_json(
        self,
        evaluation,
        filename="accuracy_report.json"
    ):

        with open(filename, "w", encoding="utf-8") as f:

            json.dump(
                evaluation,
                f,
                indent=4
            )

        return filename


# --------------------------------------------------------
# Example
# --------------------------------------------------------

if __name__ == "__main__":

    predicted = [

        {"artifact_id": "ART-001"},

        {"artifact_id": "ART-002"},

        {"artifact_id": "ART-003"},

        {"artifact_id": "ART-005"},

        {"artifact_id": "ART-003"},

        {"artifact_id": ""},

        {},

        "ART-006"

    ]

    expected = []

    try:

        with open(
            "evaluation/ground_truth.json",
            "r",
            encoding="utf-8"
        ) as f:

            ground_truth = json.load(f)

        # Example component lookup
        component = "battery"

        expected = ground_truth.get(
            component,
            []
        )

    except Exception as e:

        print("Ground Truth Error:", e)

        expected = []

    engine = AccuracyEngine()

    result = engine.evaluate(
        predicted,
        expected
    )

    print(json.dumps(result, indent=4))

    engine.export_json(result)

    print("\nAccuracy report exported.")