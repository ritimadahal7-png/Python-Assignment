
def total(*nums):
    return sum(nums)

def show(**info):
    for k, v in info.items():
        print(k, v)

print(total(1, 2, 3, 4))

show(city="pokhara", year=2025)

data = [3, 4]
print(total(*data))
