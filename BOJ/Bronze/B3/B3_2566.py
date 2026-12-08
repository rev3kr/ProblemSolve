arr = [list(map(int, input().split())) for _ in range(9)]
row = 0
col = 0
tmp = 0
for i in range(9):
    if max(arr[i]) >= tmp:
        row = i+1
        tmp = max(arr[i])
        col = arr[i].index(tmp) + 1
print("%d\n%d %d" % (tmp, row, col))