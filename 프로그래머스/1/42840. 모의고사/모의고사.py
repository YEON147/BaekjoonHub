def solution(answers):
    answer = []
    cnt = [0,0,0]
    
    s1 = [1, 2, 3, 4, 5]
    s2 = [2, 1, 2, 3, 2, 4, 2, 5]
    s3 = [3, 3, 1, 1, 2, 2, 4, 4, 5, 5]
    
    for i, a in enumerate(answers):
        if a == s1[i%len(s1)]: cnt[0] += 1
        if a == s2[i%len(s2)]: cnt[1] += 1
        if a == s3[i%len(s3)]: cnt[2] += 1

    return [i+1 for i, c in enumerate(cnt) if c == max(cnt)]