import heapq

def astar(grid,start,goal):
    pq=[(0,start,[start])]
    visited=[]

    while pq:
        cost,current,path = heapq.heappop(pq)
        if current == goal:
            return path+[current]
        if current in visited:
            continue
        visited.append(current)

        x,y = current

        for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
            nx,ny = x+dx,y+dy
            if 0<=nx<5 and 0<=ny<5 and grid[nx][ny]==0:
                h= abs(nx-goal[0])+(ny-goal[1])
                heapq.heappush(pq,(cost+h,(nx,ny),path+[(nx,ny)]))

grid = [[0,0,0,0,0],[0,1,0,1,0],[0,1,1,0,0,1],[0,1,1,1,0],[0,0,1,1,0]]
start=(0,0)
goal=(4,4)
print(astar(grid,start,goal))