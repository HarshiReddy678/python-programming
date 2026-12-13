a = [1,2,3,4]
b = [3,4,5,6]
a2 = set(a)
b2 = set(b)
c = a2 - b2
d = b2 - a2
c = c|d
print(sorted(list(c)))
