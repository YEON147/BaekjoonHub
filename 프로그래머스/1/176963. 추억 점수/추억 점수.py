def solution(name, yearning, photo):
    answer = 0
    score = dict(zip(name, yearning))
    return [sum(score.get(name, 0) for name in line) for line in photo]