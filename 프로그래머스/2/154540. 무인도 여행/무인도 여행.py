def solution(maps):
    ans = []
    N, M = len(maps), len(maps[0])
    D = [[0,1], [1,0], [0,-1], [-1,0]]  #우하좌상
    maps = list(map(list, maps))
    
    for i in range(N):
        for j in range(M):
            if maps[i][j].isdigit():
                total = int(maps[i][j])
                stack = [(i, j)]
                maps[i][j] = 'X'
                
                while stack:
                    x, y = stack.pop()
                    for dx, dy in D:
                        nx, ny = x+dx, y+dy
                        
                        if nx < 0 or nx >= N or ny < 0 or ny >= M:
                            continue
                        if maps[nx][ny] == 'X':
                            continue
                            
                        total += int(maps[nx][ny])
                        stack.append((nx,ny))
                        maps[nx][ny] = 'X'
                        
                ans.append(total)
    return sorted(ans) if ans else [-1]