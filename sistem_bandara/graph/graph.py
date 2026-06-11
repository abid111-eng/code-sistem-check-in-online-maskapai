class Graph:
    def __init__(self):
        # adjacency list: {node: [(neighbor, weight), ...]}
        self.graph = {}

    def add_edge(self, u, v, weight):
        if u not in self.graph:
            self.graph[u] = []
        if v not in self.graph:
            self.graph[v] = []

        # simpan directed edge u -> v
        self.graph[u].append((v, weight))

