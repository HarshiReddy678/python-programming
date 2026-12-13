a = [1,2,3]
b = [4,5,6]
a2 = set(a)
b2 = set(b)
if a2.isdisjoint(b2):
  print("Disjoint")
else:
  print("Not disjoint")
        
