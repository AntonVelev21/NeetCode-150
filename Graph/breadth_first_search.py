from collections import deque

graph = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A", "D", "E"],
    "D": ["B", "C", "F"],
    "E": ["C", "F"],
    "F": ["D", "E"],
    "G": [],
}

def bfs(graph_ds, start):
    """Return the nodes in the order BFS visits them."""
    checked = set()
    queue = deque()
    queue += start
    checked_nodes_stack = []
    while queue:
        curr_letter = queue.popleft()
        if curr_letter not in checked:
            checked.add(curr_letter)
            queue += graph_ds[curr_letter]
            checked_nodes_stack.append(curr_letter)
    return checked_nodes_stack


def distances(graph_ds, start):
    """Return {node: fewest edges from start} for reachable nodes."""
    nodes = {}
    queue = deque()
    queue += start
    nodes[start] = 0
    while queue:
        curr_letter = queue.popleft()
        for neighbour in graph_ds[curr_letter]:
            if neighbour not in nodes:
                nodes[neighbour] = nodes[curr_letter] + 1
                queue += graph_ds[curr_letter]

    return nodes


def shortest_path(graph_ds, start, target):
    """Return a shortest path as a list, or None if there isn't one."""
    nodes_parents = {}
    queue = deque()
    queue += start
    nodes_parents[start] = []
    while queue:
        curr_letter = queue.popleft()
        for neighbour in graph_ds[curr_letter]:
            if neighbour not in nodes_parents:
                nodes_parents[neighbour] = [curr_letter] + [x for x in nodes_parents[curr_letter]]
                queue += graph_ds[curr_letter]

            if neighbour == target:
                result = []
                for i in range(len(nodes_parents[neighbour]) - 1, -1, -1):
                    n = nodes_parents[neighbour][i]
                    result.append(n)
                result.append(neighbour)
                return result

    return None

assert bfs(graph, "A") == ["A", "B", "C", "D", "E", "F"]
assert distances(graph, "A") == {"A": 0, "B": 1, "C": 1, "D": 2, "E": 2, "F": 3}
assert shortest_path(graph, "A", "F") == ["A", "B", "D", "F"]
assert shortest_path(graph, "A", "G") is None
print("All tests passed!")