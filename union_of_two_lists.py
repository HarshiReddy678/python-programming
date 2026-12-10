list1 = [1,2,3,4]
list2 = [3,4,5,6]
list3 = set(list1)
list4 = sorted(list(list3))
for letter in list2:
  if letter not in list1:
    list4.append(letter)
print(sorted(list4))
