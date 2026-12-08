arr = [[0] * 100 for j in range(100)]
t = int(input())
for _ in range(t):
    n, m = map(int, input().split())
    for i in range(n, 10+n):
        arr[i][m:m+10] = [1 for _ in range(10)]
total = 0
for i in range(100):
    for j in range(100):
        total += arr[i][j]
print(total)