a, b = map(int, input().split())
c = int(input())

time = a*60 + b + c
if time >= 1440: time -= 1440
print("%d %d" % (time//60, time%60))