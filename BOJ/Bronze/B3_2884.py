a, b = map(int, input().split())
time = a*60 + b - 45
if time < 0:
    time += 1440
print("%d %d" % (time//60, time%60))