s = input()
d = {}

for char in s:
    d[char] = d.get(char, 0) + 1

print(max(d, key=d.get))