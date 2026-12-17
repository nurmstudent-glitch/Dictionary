words = input().split()
d = {}

for word in words:
    letter = word[0]

    if letter not in d:
        d[letter] = []

    d[letter].append(word)

print(d)