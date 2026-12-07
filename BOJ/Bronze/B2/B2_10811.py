n, m = map(int, input().split())
arr = [i for i in range(1, n+1)]
for _ in range(m):
    i, j = map(int, input().split())
    for k in range(i-1, (i+j-1)//2):
        arr[k], arr[i+j-2-k] = arr[i+j-2-k], arr[k]
print(*arr)