import math
def solution(progresses, speeds):
    answer = []
    P = list(map(lambda x, s: math.ceil((100-x)/s), progresses, speeds))

    cur = P[0] 
    cnt = 1

    for i in range(1, len(P)):
        if P[i] <= cur:
            cnt += 1
        else:
            answer.append(cnt)
            cur = P[i]
            cnt = 1
    answer.append(cnt)
    return answer