n = input()
n = n.lower()
vowels = "aeiou"
count = 0
for letter in n:
  if letter in vowels:
    count += 1
print(count)
