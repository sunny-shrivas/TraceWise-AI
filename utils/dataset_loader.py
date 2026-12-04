import json
from pathlib import Path


class DatasetLoader:

    def __init__(self):

        self.base_path = (
            Path(__file__).resolve().parent.parent
            / "Hackathon_Project"
            / "KnowledgeGraph"
        )

    def load_knowledge_graphs(self):

        graphs = {}

        if not self.base_path.exists():
            print(f"KnowledgeGraph folder not found: {self.base_path}")
            return graphs

        for file in self.base_path.glob("*.json"):

            try:

                with open(file, "r", encoding="utf-8") as f:

                    graphs[file.stem] = json.load(f)

            except Exception as e:

                print(f"Failed to load {file.name}: {e}")

        return graphs

    def load(self):

        return {
            "graphs": self.load_knowledge_graphs()
        }


if __name__ == "__main__":

    loader = DatasetLoader()

    dataset = loader.load()

    print(f"\nLoaded {len(dataset['graphs'])} Knowledge Graph(s)\n")

    for graph in dataset["graphs"]:

        print(graph)