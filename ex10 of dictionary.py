n = int(input())
d = {}

for i in range(n):
    name, score = input().split()
    d[name] = int(score)

print(d)
print(max(d, key=d.get))