total = 0
s = input()
for i in s:
    if "A" <= i <= "C": total += 3
    if "D" <= i <= "F": total += 4
    if "G" <= i <= "I": total += 5
    if "J" <= i <= "L": total += 6
    if "M" <= i <= "O": total += 7
    if "P" <= i <= "S": total += 8
    if "T" <= i <= "V": total += 9
    if "W" <= i <= "Z": total += 10
print(total)