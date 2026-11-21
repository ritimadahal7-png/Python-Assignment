for ch in "AI":
    print(ch)
    total =0
    for n in [4,8,15]:
        total+=n
        print("total=",total)
    lett = "123"
print("1" in lett)

a = 1
b = 1.5
c = [1, 2, 3]
print(type(a))
print(type(b))
print(type(c))

print(list(range(5)))
print(list(range(2,10,3)))
print(list(range(5,0,-2)))
for i in range(3):
 print("Row",i)


 j = 1

for i in range(1, 11):
    print(f"{i} * {j} = {i*j}")
    j += 1

j = 2

for i in range(1, 11):
    print(f"{j} * {i} = {j*i}")
