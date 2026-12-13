a = [1,2,3,5,6,7,8,9,10]
b = sorted(a)
for i in range(1,b[-1]):
  if i not in a:
    print(i)
