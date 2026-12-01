
# Restaurant Bill Splitter

# 1. Store prices and quantities
momo_price = 180
momo_quantity = 2

thakali_price = 450
thakali_quantity = 1

lassi_price = 120
lassi_quantity = 3

friends = 3
service_rate = 10
vat_rate = 13
note_value = 500

# 2. Calculate subtotal
subtotal = (momo_price * momo_quantity) + (thakali_price * thakali_quantity) + (lassi_price * lassi_quantity)

# 3. Calculate service charge
service = subtotal * service_rate / 100

# 4. Calculate VAT
vat = (subtotal + service) * vat_rate / 100

# 5. Calculate grand total
grand_total = subtotal + service + vat

# 6. Split the bill
each_friend = grand_total / friends

# 7. Calculate Rs 500 notes
notes_needed = int(grand_total) // note_value
remaining = grand_total % note_value

# 8. Print the bill
print(f"Subtotal       : Rs {subtotal:.2f}")
print(f"Service (10%)  : Rs {service:.2f}")
print(f"VAT (13%)      : Rs {vat:.2f}")
print(f"Grand total    : Rs {grand_total:.2f}")
print(f"Each friend    : Rs {each_friend:.2f}")
print(f"Rs 500 notes needed: {notes_needed} | remaining Rs {remaining:.2f}")

# 9. Check data types
print(type(subtotal))
print(type(grand_total))
