def solution(d, budget):
    total = 0
    cnt = 0
    d.sort()
    for x in d:
        if total+x <= budget:
            total += x
            cnt += 1
        else:
            break
        
    return cnt


