"""Compare two connectivity requirements on the same candidate network."""
from pathlib import Path
import json
from src.kruskal import kruskal
from src.steiner import steiner_tree


def compare():
    data = json.loads(Path(__file__).with_name("network.json").read_text())
    graph, required = data["graph"], data["terminals"]
    baseline = kruskal(graph)
    if len(baseline) != len(graph) - 1:
        raise ValueError("Disconnected network")
    tree, cost = steiner_tree(graph, required)
    return len(graph), len(required), sum(w for _, _, w in baseline), cost, tree


if __name__ == "__main__":
    n, k, full, subset, edges = compare()
    print(f"All {n} locations: ${full:,.2f}")
    print(f"{k} required locations via {len(edges)} links: ${subset:,.2f}")
    print(f"Modeled difference: ${full - subset:,.2f}")
