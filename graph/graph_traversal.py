import networkx as nx
from graph.graph_builder import build_graph


def get_impacted_artifacts(start_node):
    """
    Returns every downstream artifact that depends on start_node.
    """

    graph, artifact_map = build_graph()

    impacted = list(nx.descendants(graph, start_node))

    impacted.sort()

    results = []

    for node in impacted:
        results.append(artifact_map[node])

    return results


def main():

    start = input("Enter starting Artifact ID (Example: REQ-001): ")

    impacted = get_impacted_artifacts(start)

    print("\nImpacted Artifacts\n")

    if not impacted:
        print("No impacted artifacts found.")
        return

    for artifact in impacted:
        print(
            f"{artifact['id']} | "
            f"{artifact['name']} | "
            f"{artifact['type']}"
        )


if __name__ == "__main__":
    main()