from collections import deque
def bfs(maze,start,goal):
  row=len(maze)
  col=len(maze[0])
  queue=deque([(start,[start])])
  visited={start}
  dimentions=[
      (-1,0),
      (1,0),
      (0,-1),
      (0,1)   
  ]
  while(queue):
    (x,y),path=queue.popleft()
    if (x,y)==goal:
      return path
    for dx,dy in dimentions:
      nx,ny=dx+x,dy+y
      if(0<=nx<row and 0<=ny<col and (nx,ny) not in visited and maze[nx][ny]==0):
        visited.add((nx,ny))
        queue.append(((nx,ny),path+[(nx,ny)]))
  return None
maze=[[0,0,1,0,0],
      [0,0,1,0,1],
      [1,0,0,0,0],
      [1,1,1,0,1],
      [0,0,0,0,0]]
start=(0,0)
goal=(4,0)
result=bfs(maze,start,goal)
if result:
  print(result)
  print(len(result)-1)
else:
  print ("path not found")