"""Abstract graph propagation practical for PROJECT ABYSS Day 001.

This is a graph-theory teaching model, NOT a biological neuron simulator.
It omits membrane dynamics, synapses, weights, delays, thresholds,
inhibition, neuromodulation, and plasticity.
"""
from collections import deque


def make_chain(n: int) -> dict[int, list[int]]:
    if n < 1:
        raise ValueError("n must be at least 1")
    return {
        i: [j for j in (i - 1, i + 1) if 0 <= j < n]
        for i in range(n)
    }


def make_star(n: int) -> dict[int, list[int]]:
    if n < 1:
        raise ValueError("n must be at least 1")
    graph = {i: [] for i in range(n)}
    for node in range(1, n):
        graph[0].append(node)
        graph[node].append(0)
    return graph


def make_ring(n: int) -> dict[int, list[int]]:
    if n < 3:
        raise ValueError("a ring requires at least 3 nodes")
    return {
        node: [(node - 1) % n, (node + 1) % n]
        for node in range(n)
    }


def signal_steps(graph: dict[int, list[int]], start: int) -> dict[int, int]:
    """Return unweighted shortest-path distances from start."""
    if start not in graph:
        raise ValueError("start node must exist in graph")

    distances = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()
        for neighbor in graph[current]:
            if neighbor not in graph:
                raise ValueError(f"neighbor {neighbor} is not a graph node")
            if neighbor not in distances:
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)

    return distances


def compare_networks(n: int = 10) -> dict[str, dict[int, int]]:
    networks = {
        "chain": make_chain(n),
        "star": make_star(n),
        "ring": make_ring(n),
    }
    return {
        name: signal_steps(graph, start=0)
        for name, graph in networks.items()
    }


if __name__ == "__main__":
    for name, distances in compare_networks().items():
        print(f"{name}:")
        print(f"  reachable nodes: {len(distances)}")
        print(f"  maximum shortest-path steps: {max(distances.values())}")
        print(f"  distances: {distances}")
