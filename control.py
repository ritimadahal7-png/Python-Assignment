names = ["Asha","Ravi","Mina"]
scores = [88, 72, 95]
for i, n in enumerate(names, start=1):
  print(i, n)
print(dict(zip(names,scores)))
print(sorted(scores,reverse=True))