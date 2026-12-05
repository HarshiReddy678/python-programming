n = int(input())
count = 0
number = n
total = 0
temp = n
while temp>0:
  count += 1
  temp//=10
while n>0:
  digit = n%10
  power = digit**count
  total += power
  n//=10
if total == number:
  print("Armstrong number")
else:
  print("Not an armstrong number")
