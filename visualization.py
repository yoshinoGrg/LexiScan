
from graphviz import Digraph


def create_dfa_graph(active_state="q0"):

    graph = Digraph("LexiScan_DFA")

    graph.attr(
        rankdir="LR",
        bgcolor="transparent",
        pad="0.4",
        nodesep="0.6",
        ranksep="0.8"
    )

    graph.attr(
        "node",
        fontname="Arial",
        fontsize="13",
        style="filled",
        color="#64748b",
        fontcolor="#ffffff"
    )

    graph.attr(
        "edge",
        color="#94a3b8",
        fontcolor="#94a3b8",
        fontname="Arial",
        fontsize="11"
    )

    states = {
        "q0": "Start",
        "q1": "Identifier",
        "q2": "Integer",
        "q3": "Decimal Point",
        "q4": "Float",
        "qd": "Dead State"
    }

    accepting_states = {"q1", "q2", "q4"}

    graph.node(
        "start",
        label="",
        shape="point",
        fillcolor="#94a3b8"
    )

    for state, description in states.items():

        shape = (
            "doublecircle"
            if state in accepting_states
            else "circle"
        )

        fillcolor = "#1e293b"

        if state == active_state:
            fillcolor = (
                "#dc2626"
                if state == "qd"
                else "#15803d"
            )

        graph.node(
            state,
            label=f"{state}\n{description}",
            shape=shape,
            fillcolor=fillcolor,
            penwidth="3" if state == active_state else "1"
        )

    graph.edge("start", "q0")

    graph.edge("q0", "q1", label="Letter / _")
    graph.edge("q0", "q2", label="Digit")

    graph.edge(
        "q1", "q1",
        label="Letter / Digit / _"
    )

    graph.edge("q2", "q2", label="Digit")
    graph.edge("q2", "q3", label=".")
    graph.edge("q3", "q4", label="Digit")
    graph.edge("q4", "q4", label="Digit")

    graph.edge(
        "q0", "qd",
        label="Other / .",
        style="dashed"
    )

    graph.edge(
        "q1", "qd",
        label="Other / .",
        style="dashed"
    )

    graph.edge(
        "q2", "qd",
        label="Letter / Other",
        style="dashed"
    )

    graph.edge(
        "q3", "qd",
        label="Non-digit",
        style="dashed"
    )

    graph.edge(
        "q4", "qd",
        label="Non-digit",
        style="dashed"
    )

    graph.edge(
        "qd", "qd",
        label="Any character"
    )

    return graph
