n = [1,2,3,4,5,6]
even = 0
odd = 0
for num in n:
  if num%2 == 0:
    even += num
  else:
    odd += num
print("Even sum: ",even)
print("Odd sum: ",odd)
