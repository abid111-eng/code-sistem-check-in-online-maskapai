from collections import deque


def bfs_route(graph_adj, start, goal):
    """Cari rute dari start ke goal memakai BFS.

    graph_adj: dict {node: [(neighbor, weight), ...]}
    Mengembalikan list node path, atau None jika tidak ditemukan.
    """
    if start == goal:
        return [start]

    if start not in graph_adj or goal not in graph_adj:
        # goal mungkin ada sebagai neighbor; tetap boleh jalan jika start ada
        if start not in graph_adj:
            return None

    visited = set([start])
    parent = {start: None}
    q = deque([start])

    while q:
        node = q.popleft()
        for neighbor, _weight in graph_adj.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = node
                if neighbor == goal:
                    # reconstruct
                    path = []
                    cur = goal
                    while cur is not None:
                        path.append(cur)
                        cur = parent[cur]
                    return list(reversed(path))
                q.append(neighbor)

    return None

