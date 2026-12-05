a = int(input())
b = int(input())
divisors = 0
largest = 0
for i in range(1,a+1):
  if a%i == 0 and b%i == 0:
    divisors += 1
    if i>largest:
      largest = i
print(largest)
