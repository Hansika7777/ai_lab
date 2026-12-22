
def dfs(grid, x, y, visited):
    rows = len(grid)
    cols = len(grid[0])

    
    if (x < 0 or x >= rows or
        y < 0 or y >= cols or
        grid[x][y] == 0 or
        (x, y) in visited):
        return 0

    
    visited.add((x, y))


    reward = grid[x][y]

    
    directions = [
        (-1, 0),  
        (1, 0),   
        (0, -1),  
        (0, 1)    
    ]

    
    for dx, dy in directions:
        nx = x + dx
        ny = y + dy

        reward += dfs(grid, nx, ny, visited)

    return reward



grid = [
    [2, 5, 0],
    [3, 0, 4],
    [1, 6, 8]
]

visited = set()


start_x = 0
start_y = 0

total_reward = dfs(grid, start_x, start_y, visited)

print("Visited positions:", visited)
print("Total reward collected:", total_reward)
