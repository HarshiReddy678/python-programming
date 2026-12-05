n = int(input())
count = 0
if n == 0:
    count = 1
else:
  while n>0:
  digit = n%10
  n //= 10
  count += 1
print(count)
