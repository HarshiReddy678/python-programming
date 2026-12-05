a = int(input())
number = a
rev_num = 0
while a>0:
  digit = a%10
  a //= 10
  rev_num = rev_num*10 + digit
if number == rev_num:
  print("It is a palindrome")
else:
  print("The entered number is not a palindrome")
