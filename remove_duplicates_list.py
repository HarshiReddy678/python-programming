n = [1,2,2,3,4,3,5]
result = []
for letter in n:
  if letter not in result:
    result.append(letter)
print(result)
