#!/usr/bin/env python3
"""topological_sort — Kahn's algorithm for DAG ordering. Zero deps."""
from collections import deque

class Graph:
    def __init__(self):
        self.adj = {}
        self.in_degree = {}

    def add_edge(self, u, v):
        self.adj.setdefault(u, []).append(v)
        self.adj.setdefault(v, [])
        self.in_degree.setdefault(u, 0)
        self.in_degree[v] = self.in_degree.get(v, 0) + 1

    def topo_sort(self):
        q = deque(n for n in self.adj if self.in_degree.get(n, 0) == 0)
        result = []
        while q:
            node = q.popleft()
            result.append(node)
            for nb in self.adj.get(node, []):
                self.in_degree[nb] -= 1
                if self.in_degree[nb] == 0:
                    q.append(nb)
        if len(result) != len(self.adj):
            raise ValueError("Cycle detected")
        return result

def main():
    g = Graph()
    deps = [("compile","link"),("parse","compile"),("lex","parse"),("link","deploy"),("test","deploy")]
    for u, v in deps:
        g.add_edge(u, v)
    print("Build pipeline order:", " -> ".join(g.topo_sort()))

if __name__ == "__main__":
    main()
