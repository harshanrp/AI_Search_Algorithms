import heapq

def ucs(graph, start, goal):
    visited = set()
    pq = []
    heapq.heappush(pq, (0, [start]))  # (cost, path)

    while pq:
        cost, path = heapq.heappop(pq)
        node = path[-1]

        if node == goal:
            print(f"Path: {path} with total cost {cost}")
            return

        if node not in visited:
            visited.add(node)
            for neighbour, edge_cost in graph.get(node, []):
                heapq.heappush(pq, (cost + edge_cost, path + [neighbour]))
            visited.add(node)
    print("Not found")


graph = eval(input("Enter the graph as a dictionary (with costs): "))
start = input("Enter the start node: ")
goal = input("Enter the goal node: ")