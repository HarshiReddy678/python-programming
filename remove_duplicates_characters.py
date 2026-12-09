n = input()
result = ""
for letter in n:
  if letter not in result:
    result += letter
print(result)
