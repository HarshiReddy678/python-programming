n = input()
word = list(n)
for i in range(len(word)-1,-1,-1):
  if word[i] == " ":
    word.pop(i)
print(''.join(word))

