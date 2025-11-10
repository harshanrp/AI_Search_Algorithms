import heapq

def astar(graph, heuristic, start, goal):
    print("23BBS0001")
    queue = []
    heapq.heappush(queue, (heuristic[start], 0, [start]))
    visited = {start: 0}

    while queue:
        f, g, path = heapq.heappop(queue)
        node = path[-1]

        if node == goal:
            print(f"Path found: {path} with total cost = {g}")
            return

        for neighbour, cost in graph.get(node, []):
            new_g = g + cost
            if neighbour not in visited or new_g < visited[neighbour]:
                visited[neighbour] = new_g
                heapq.heappush(queue, (new_g + heuristic[neighbour], new_g, path + [neighbour]))
    print("No path found.")

graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2)],
    'C': [('E', 1)],
    'D': [('F', 5)],
    'E': [('F', 1)],
    'F': []
}
heuristic = {'A': 7, 'B': 6, 'C': 4, 'D': 5, 'E': 1, 'F': 0}
astar(graph, heuristic, 'A', 'F')
