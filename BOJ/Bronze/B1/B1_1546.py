n = int(input())
arr = list(map(int, input().split()))
total = 0
for i in arr:
    total += (i/max(arr))*100
print(total/n)