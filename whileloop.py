n = 1
while n <= 100:
    n *= 2

print(n)

count = 3

while count > 0:
    print("T-minus", count)
    count -= 1      

    for n in range(2, 8):
     if n == 4:
        continue
     if n == 6:
        break
     print(n)