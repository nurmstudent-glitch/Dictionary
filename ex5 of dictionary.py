a, b = input().split()

if sorted(a) == sorted(b):
    print("Anagram")
else:
    print("Not Anagram")