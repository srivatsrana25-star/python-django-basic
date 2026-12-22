# 8. Electricity bill calculator based on units consumed.
# Slab rates:
#   First 100 units: ₹5/unit
#   Next 100 units (101-200): ₹7/unit
#   Above 200 units: ₹10/unit

units = float(input("Enter units consumed: "))

if units < 0:
    print("Units cannot be negative.")
else:
    if units <= 100:
        bill = units * 5
    elif units <= 200:
        bill = (100 * 5) + ((units - 100) * 7)
    else:
        bill = (100 * 5) + (100 * 7) + ((units - 200) * 10)
    print(f"Total electricity bill for {units:.2f} units = ₹{bill:.2f}")
