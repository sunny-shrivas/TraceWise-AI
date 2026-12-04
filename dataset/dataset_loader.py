import os
import json
import pandas as pd


class DatasetLoader:

    """
    Enterprise Dataset Loader

    Loads every engineering dataset generated inside

    Hackathon_Project/

        Excel/
        Docs/
        KnowledgeGraph/
        Versions/
        Outputs/
        changes/

    Creates indexes that every AI agent can reuse.
    """

    def __init__(self, base_path="Hackathon_Project"):

        self.base_path = base_path

        self.excel_path = os.path.join(base_path, "Excel")
        self.docs_path = os.path.join(base_path, "Docs")
        self.graph_path = os.path.join(base_path, "KnowledgeGraph")
        self.version_path = os.path.join(base_path, "Versions")
        self.output_path = os.path.join(base_path, "Outputs")
        self.change_path = os.path.join(base_path, "changes")

        self.dataset = {

            "excel": {},

            "graphs": {},

            "versions": {},

            "changes": {},

            "reports": {},

            "statistics": {}
        }

    # -------------------------------------------------------
    # Excel Loader
    # -------------------------------------------------------

    def load_excel(self):

        if not os.path.exists(self.excel_path):
            return

        for file in sorted(os.listdir(self.excel_path)):

            if not file.endswith(".xlsx"):
                continue

            try:

                df = pd.read_excel(
                    os.path.join(
                        self.excel_path,
                        file
                    )
                )

                self.dataset["excel"][file] = df

            except Exception as e:

                print(f"[Excel Error] {file}")

                print(e)

    # -------------------------------------------------------
    # Knowledge Graph Loader
    # -------------------------------------------------------

    def load_graphs(self):

        if not os.path.exists(self.graph_path):
            return

        for file in sorted(os.listdir(self.graph_path)):

            if not file.endswith(".json"):
                continue

            try:

                with open(

                    os.path.join(
                        self.graph_path,
                        file
                    ),

                    "r",

                    encoding="utf-8"

                ) as f:

                    self.dataset["graphs"][file] = json.load(f)

            except Exception as e:

                print(f"[Graph Error] {file}")

                print(e)

    # -------------------------------------------------------
    # Version Loader
    # -------------------------------------------------------

    def load_versions(self):

        if not os.path.exists(self.version_path):
            return

        for file in sorted(os.listdir(self.version_path)):

            if not file.endswith(".json"):
                continue

            try:

                with open(

                    os.path.join(
                        self.version_path,
                        file
                    ),

                    "r",

                    encoding="utf-8"

                ) as f:

                    self.dataset["versions"][file] = json.load(f)

            except Exception as e:

                print(f"[Version Error] {file}")

                print(e)

    # -------------------------------------------------------
    # Change Loader
    # -------------------------------------------------------

    def load_changes(self):

        if not os.path.exists(self.change_path):
            return

        for file in sorted(os.listdir(self.change_path)):

            if not file.endswith(".json"):
                continue

            try:

                with open(

                    os.path.join(
                        self.change_path,
                        file
                    ),

                    "r",

                    encoding="utf-8"

                ) as f:

                    self.dataset["changes"][file] = json.load(f)

            except Exception as e:

                print(f"[Change Error] {file}")

                print(e)

    # -------------------------------------------------------
    # Historical Reports
    # -------------------------------------------------------

    def load_reports(self):

        if not os.path.exists(self.output_path):
            return

        for file in sorted(os.listdir(self.output_path)):

            if not file.endswith(".json"):
                continue

            try:

                with open(

                    os.path.join(
                        self.output_path,
                        file
                    ),

                    "r",

                    encoding="utf-8"

                ) as f:

                    self.dataset["reports"][file] = json.load(f)

            except Exception as e:

                print(f"[Report Error] {file}")

                print(e)

    # -------------------------------------------------------
    # Statistics
    # -------------------------------------------------------

    def generate_statistics(self):

        total_rows = 0

        total_columns = 0

        total_nodes = 0

        total_edges = 0

        for df in self.dataset["excel"].values():

            total_rows += len(df)

            total_columns += len(df.columns)

        for graph in self.dataset["graphs"].values():

            total_nodes += len(graph)

            for node in graph.values():

                if isinstance(node, dict):

                    total_edges += len(

                        node.get(

                            "connected_components",

                            []

                        )

                    )

        self.dataset["statistics"] = {

            "excel_files":

                len(self.dataset["excel"]),

            "knowledge_graphs":

                len(self.dataset["graphs"]),

            "version_files":

                len(self.dataset["versions"]),

            "change_requests":

                len(self.dataset["changes"]),

            "historical_reports":

                len(self.dataset["reports"]),

            "documents":

                len(

                    [

                        f for f in os.listdir(self.docs_path)

                        if f.endswith(".pdf")

                    ]

                )

                if os.path.exists(self.docs_path)

                else 0,

            "rows":

                total_rows,

            "columns":

                total_columns,

            "graph_nodes":

                total_nodes,

            "graph_edges":

                total_edges

        }

    # -------------------------------------------------------
    # Build Graph Index
    # -------------------------------------------------------

    def build_node_index(self):

        index = {}

        for graph_name, graph in self.dataset["graphs"].items():

            for node, value in graph.items():

                index[node] = {

                    "graph": graph_name,

                    "data": value

                }

        self.dataset["node_index"] = index

    # -------------------------------------------------------
    # Public Loader
    # -------------------------------------------------------

    def load(self):

        print("\nLoading Enterprise Dataset...\n")

        self.load_excel()

        self.load_graphs()

        self.load_versions()

        self.load_changes()

        self.load_reports()

        self.generate_statistics()

        self.build_node_index()

        print("Enterprise Dataset Loaded Successfully.\n")

        return self.dataset


# -------------------------------------------------------
# Test
# -------------------------------------------------------

if __name__ == "__main__":

    loader = DatasetLoader()

    dataset = loader.load()

    print("=" * 60)

    print("ENTERPRISE DATASET SUMMARY")

    print("=" * 60)

    for key, value in dataset["statistics"].items():

        print(f"{key:<25}: {value}")

    print("=" * 60)

    print(

        f"Indexed Nodes : "

        f"{len(dataset['node_index'])}"

    )