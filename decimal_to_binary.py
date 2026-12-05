n = int(input())
binary_number = 0
result_number = 1
if n == 0:
  binary = 0
else:
  while n>0:
      digit = n%2
      binary_number = binary_number + digit*result_number
      result_number *= 10
      n //= 2
print(binary_number)
