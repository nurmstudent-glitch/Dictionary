words = input().split()
d = {}

for word in words:
    n = len(word)

    if n not in d:
        d[n] = []

    d[n].append(word)

print(d)