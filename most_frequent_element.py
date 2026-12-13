a = [4,2,7,2,4,2,9,4,4,7,4]
b = set(a)
largest = 0
result = 0
for num in b:
  count = 0
  for number in a:
    if number == num:
      count += 1
  if count>largest:
    largest = count
    result = num
print(result)
