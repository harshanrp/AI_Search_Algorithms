def dfs(graph, start, goal):
    visited = set()
    stack = [[start]]

    if start == goal:
        print(f"Path found: {start}")
        return
    
    while stack:
        path = stack.pop()
        node = path[-1]

        if node not in visited:
            for neighbour in graph.get(node,[]):
                new_path = path + [neighbour]
                stack.append(new_path)

                if neighbour == goal:
                    print(f"Path found: {new_path}")
                    return
            visited.add(node)
    print("No path found")

graph = eval(input("Enter the dictionary:"))
start = input("Enter the start node: ")
goal = input("Enter the goal node: ")
dfs(graph,start,goal)