import heapq

goal = [[1,2,3],[4,5,6],[7,8,0]]

def h(start):
    c=0
    for i in range(3):
        for j in range(3):
            if start[i][j]!=0 and start[i][j]!=goal[i][j]:
                c+=1
    return c

def solve(start):
    pq=[((h(start),start,[]))]
    visited=[]

    while pq:
        _,state,path=heapq.heappop(pq)
        if state == goal:
            return path+[state]
        if state in visited:
            continue
        visited.append(state)

        for i in range(3):
            for j in range(3):
                if state[i][j]==0:
                    x,y=i,j
        
        moves = [(1,0),(-1,0),(0,1),(0,-1)]
        for dx,dy in moves:
            nx,ny = x+dx,y+dy
            if 0<=nx<3 and 0<=ny<3:
                new = [r[:]for r in state]
                new[x][y],new[nx][ny] = new[nx][ny],new[x][y]
                heapq.heappush(pq,(h(new),new,path+[state]))

start = [[1,2,3],[4,0,5],[7,8,6]]

ans = solve(start)
for s in ans:
    for r in s:
        print(r)
    print()