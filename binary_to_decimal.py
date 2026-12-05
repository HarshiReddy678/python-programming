n = int(input())
total = 0
power = 0
while n>0:
  digit = n%10
  total = digit*(2**power) + total
  power +=1
  n//=10
print(total)
