import json
import os
import networkx as nx

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

ARTIFACTS_FILE = os.path.join(BASE_DIR, "data", "artifacts.json")
RELATIONSHIPS_FILE = os.path.join(BASE_DIR, "data", "relationships.json")


def build_graph():
    graph = nx.DiGraph()

    # Load artifacts
    with open(ARTIFACTS_FILE, "r") as f:
        artifacts = json.load(f)

    artifact_map = {}

    for artifact in artifacts:
        artifact_map[artifact["id"]] = artifact

        graph.add_node(
            artifact["id"],
            name=artifact["name"],
            type=artifact["type"],
            component=artifact["component"]
        )

    # Load relationships
    with open(RELATIONSHIPS_FILE, "r") as f:
        relationships = json.load(f)

    for item in relationships:

        child = item["id"]

        for parent in item["depends_on"]:
            graph.add_edge(parent, child)

    return graph, artifact_map


if __name__ == "__main__":

    graph, artifact_map = build_graph()

    print("Nodes:", graph.number_of_nodes())
    print("Edges:", graph.number_of_edges())