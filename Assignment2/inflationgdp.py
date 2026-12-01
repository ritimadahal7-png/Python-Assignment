
# Inflation and GDP Growth Calculator

# 1. Future price using a loop
def future_price(price, rate, years):
    for i in range(years):
        price = price + (price * rate / 100)
    return price


# 2. Future price using recursion
def future_price_rec(price, rate, years):

    # Base case
    if years == 0:
        return price

    # Recursive call
    return future_price_rec(price * (1 + rate / 100), rate, years - 1)


# 3. Calculate percentage growth
def growth_rate(old, new):
    growth = ((new - old) / old) * 100
    return growth


# Momo price calculation
price = 150
rate = 6.5
years = 5

loop_price = future_price(price, rate, years)
recursive_price = future_price_rec(price, rate, years)

print("Future price using loop:", round(loop_price, 2))
print("Future price using recursion:", round(recursive_price, 2))


# GDP and inflation data
gdp = {
    2021: 36.9,
    2022: 39.5,
    2023: 40.8,
    2024: 42.9
}

inflation = {
    2022: 7.7,
    2023: 5.4,
    2024: 4.1
}

print("\nYear   GDP Growth   Inflation   Real Growth")

# Calculate GDP growth and real growth
for year in range(2022, 2025):

    old_gdp = gdp[year - 1]
    new_gdp = gdp[year]

    growth = growth_rate(old_gdp, new_gdp)
    real_growth = growth - inflation[year]

    print(f"{year}   {growth:.2f}%       {inflation[year]:.1f}%        {real_growth:.2f}%")
