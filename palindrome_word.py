n = input()
reverse = ""
for i in n:
  reverse = i + rev
if n == reverse:
  print("Palindrome")
else:
  print("Not a palindrome")
