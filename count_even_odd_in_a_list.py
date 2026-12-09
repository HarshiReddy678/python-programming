n = [1,2,3,4,5,6]
count_even = 0
count_odd = 0
for num in n:
  if num%2 == 0:
    count_even += 1
  else:
    count_odd += 1
print(f"Even Numbers: ",count_even)
print(f"Odd Numbers: ",count_odd)
