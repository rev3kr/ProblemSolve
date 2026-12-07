s = input()
arr = [-1 for _ in range(26)]
for i in range(len(s)):
    if arr[ord(s[i])-ord("a")] == -1:
        arr[ord(s[i])-ord("a")] = i
print(*arr)