from collections import deque
def solution(maps):
    N, M = len(maps), len(maps[0])
    dist = [[0]*M for _ in range(N)]
    D = [[0,1], [1,0], [0,-1], [-1,0]]  #우하좌상
    
    q = deque()
    q.append([0,0])
    dist[0][0] = 1
    
    while q:
        x, y = q.popleft()
        
        for dx, dy in D:
            nx, ny = x+dx, y+dy
            if [nx, ny] == [N-1, M-1]:
                return dist[x][y] +1
            
            if nx < 0 or nx >= N or ny < 0 or ny >= M:
                continue 
            
            if maps[nx][ny] == 0 or dist[nx][ny]:
                continue

            dist[nx][ny] = dist[x][y] + 1
            q.append([nx, ny])
    return -1