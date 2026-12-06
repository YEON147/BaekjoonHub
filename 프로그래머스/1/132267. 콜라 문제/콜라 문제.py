def solution(a, b, n):
    answer = 0
    while n//a > 0:
        bonus = n//a * b
        answer += bonus 
        n = n%a + bonus
    return answer