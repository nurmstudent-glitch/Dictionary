s = input()

d = {'vowels': 0, 'consonants': 0}

for char in s:
    if char.isalpha():
        if char in 'aeiou':
            d['vowels'] += 1
        else:
            d['consonants'] += 1

print(d)