def calculate_bill(units):
    if units <= 100:
        bill = units * 50
    else:
        bill = units * 75
    return bill

units = int(input("Enter unit consumed"))

print("Total bill amount is", calculate_bill(units), "naira")