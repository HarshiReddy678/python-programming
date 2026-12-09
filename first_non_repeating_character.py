n = input()
for letter in n:
  count = n.count(letter)
  if count == 1:
    print(letter)
    break
