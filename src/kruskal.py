"""Standalone spanning forest for the public reproduction."""


def kruskal(graph):
    parent = {v: v for v in graph}
    size = dict.fromkeys(graph, 1)

    def root(v):
        while v != parent[v]:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    result = []
    edges = ((w, u, v) for u, neighbors in graph.items() for v, w in neighbors)
    for w, u, v in sorted(edges, key=lambda edge: edge[0]):
        a, b = root(u), root(v)
        if a == b:
            continue
        if size[a] < size[b]:
            a, b = b, a
        parent[b] = a
        size[a] += size[b]
        result.append((u, v, w))
    return result
