from pyvis.network import Network
import os


class GraphVisualizer:

    def __init__(self):
        pass

    def get_color(self, artifact_type):

        colors = {

            "CELLS": "#FF6B6B",

            "THERMAL": "#4ECDC4",

            "INVERTER": "#FFD93D",

            "SOFTWARE": "#6C63FF",

            "COMMS": "#45B7D1",

            "HVIL": "#8BC34A",

            "SUPPLIERS": "#F39C12",

            "MASTER_INDEX": "#FFFFFF"

        }

        return colors.get(
            artifact_type.upper(),
            "#95A5A6"
        )

    def create_graph(self, impacted_artifacts):

        net = Network(

            height="760px",

            width="100%",

            bgcolor="#0E1117",

            font_color="white",

            directed=True

        )

        net.force_atlas_2based(

            gravity=-60,

            central_gravity=0.01,

            spring_length=180,

            spring_strength=0.05,

            damping=0.8

        )

        # -----------------------------
        # Central Node
        # -----------------------------

        net.add_node(

            "TRACEWISE",

            label="ENGINEERING\nCHANGE",

            shape="star",

            color="#00E5FF",

            size=45

        )

        previous = "TRACEWISE"

        # -----------------------------
        # Nodes
        # -----------------------------

        for artifact in impacted_artifacts:

            node = artifact["artifact_id"]

            color = self.get_color(
                artifact["type"]
            )

            title = f"""

<b>{artifact['artifact_id']}</b>

Type :
{artifact['type']}

Owner :
{artifact['owner']}

Version :
{artifact['version']}

Connections :
{artifact.get('connections',0)}

Documents :
{len(artifact.get('connected_documents',[]))}
"""

            net.add_node(

                node,

                label=node,

                title=title,

                color=color,

                borderWidth=2,

                shape="dot",

                size=25

            )

            net.add_edge(

                previous,

                node,

                color="#7FDBFF",

                width=2

            )

            previous = node

        # -----------------------------
        # Cross Links
        # -----------------------------

        ids = [

            a["artifact_id"]

            for a in impacted_artifacts

        ]

        for i in range(len(ids)-2):

            net.add_edge(

                ids[i],

                ids[i+2],

                color="#555555",

                width=1,

                physics=True

            )

        net.set_options("""

        var options = {

          "nodes": {

            "font": {

              "size":18,

              "face":"Arial"

            }

          },

          "edges": {

            "smooth":{

                "enabled":true,

                "type":"dynamic"

            }

          },

          "physics":{

             "enabled":true,

             "solver":"forceAtlas2Based"

          }

        }

        """)

        output = "graph.html"

        net.save_graph(output)

        return output