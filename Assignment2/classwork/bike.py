distance = float(input("Distance (km): "))
mileage = float(input("Bike mileage (km per litre): "))
price = float(input("Petrol price (Rs per litre): "))
petrol = distance / mileage
tripcost = petrol * price
returncost = tripcost * 2
print("Petrol needed:", petrol, "litres")
print("Trip cost: Rs", tripcost)
print("Return trip cost: Rs", returncost)