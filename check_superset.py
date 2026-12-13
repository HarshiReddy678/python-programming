a = [1,2,3,4,5]
b = [1,2,3]
a2 = set(a)
b2 = set(b)
if a2.issuperset(b2):
  print("Superset")
else:
  print("Not superset")
