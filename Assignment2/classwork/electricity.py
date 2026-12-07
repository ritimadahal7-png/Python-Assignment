units = float(input("Units used this month: "))
rate = 9.5
service_charge = 30
energy = units * rate
totalbill = energy + service_charge
print("Energy cost: Rs", energy)
print("Total electricity bill: Rs", totalbill)