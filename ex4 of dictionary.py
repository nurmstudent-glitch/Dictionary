s = input()
d = {}

for char in s:
    d[char] = d.get(char, 0) + 1

for char in s:
    if d[char] == 1:
        print(char)
        break