arr = []
for _ in range(5):
    s = input()
    if len(arr) < len(s):
        for i in range(len(arr)):
            arr[i] += s[i]
        for i in range(len(arr), len(s)):
            arr.append(s[i])
    else:
        for i in range(len(s)):
            arr[i] += s[i]
for i in arr:
    print(i, end="")