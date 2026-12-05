def solution(s, skip, index):
    answer = ''
    seq = [c for c in 'abcdefghijklmnopqrstuvwxyz' if c not in skip]
    N = len(seq)
    for ch in s:
        push = seq[(seq.index(ch)+index)%N]
        answer += push
    return answer