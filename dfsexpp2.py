
def dfs_reward(graph, reward, start):
    stack = [start]
    visited = set()
    total = 0

    while stack:
        node = stack.pop()  # Remove top of stack

        if node not in visited:
            visited.add(node)

            total = total + reward[node]

            print("Visited:", node,
                  "Reward:", reward[node],
                  "Total:", total)

            for n in reversed(graph[node]):
                if n not in visited:
                    stack.append(n)

    return total


# Graph representation
graph = {
    "A": ["B", "C"],
    "B": ["D"],
    "C": [],
    "D": []
}

# Rewards at each node
reward = {
    "A": 0,
    "B": 5,
    "C": 3,
    "D": 10
}

print("Total reward collected:",
      dfs_reward(graph, reward, "A"))
