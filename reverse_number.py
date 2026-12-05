a = int(input("Enter the number:"))
rev_number = 0
while a>0:
  digit = a%10
  a //= 10
  rev_number = rev_number*10 + digit
print("Reversed number of",a,"is",rev_number")
