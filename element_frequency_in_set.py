a = [1,2,3,2,4,1,5,2,3,1,1]
b = set(a)
for num in b:
  count = 0
  for number in a:
    if num == num:
      count += 1
print(num,"occurs",count,"times")
