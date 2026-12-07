t = int(input())
for _ in range(t):
    tmp = ""
    r, s = map(str, input().split())
    for i in s:
        tmp += i*int(r)
    print(tmp)