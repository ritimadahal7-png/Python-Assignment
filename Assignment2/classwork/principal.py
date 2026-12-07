p = float(input("Enter principal amount: "))
r = float(input("Enter yearly interest rate : "))
t = float(input("Enter number of years: "))

si = (p * r * t) / 100
print("Simple Interest:", si)
total=p*si
print("Total Amount:", total)