from collections import deque

def bfs(graph,start,goal):
    visited = set()
    queue = deque([[start]])

    if start == goal:
        print(f"Path found: {start}")
        return
    
    while queue:
        path = queue.popleft()
        node = path[-1]

        if node not in visited:
            for neighbour in graph.get(node,[]):
                new_path = path + [neighbour]
                queue.append(new_path)
                if neighbour == goal:
                    print(f"Path found: {new_path}")
                    return
            visited.add(node)
    print("No Path found")

graph = eval(input("Enter the graph as a dictionary: "))
start = input("Enter the start node: ")
goal = input("Enter the goal node: ")
bfs(graph, start, goal)
