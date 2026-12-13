a = [1,2,2,3,3,3,4,4,5,5,5,5]
b = set(a)
result = []
once = []
for num in b:
  count = 0
  for number in a:
    if number == num:
      count += 1
  if count == 1:
  once.append(num)
  else:
    result.append(num)
print("Once: ",sorted(once))
print("Repeated: ",sorted(result))
