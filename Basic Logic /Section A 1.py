name = input("Enter customer name: ")
units = int(input("Enter consumed units: "))

if units <= 100 :
    bill = units * 5

elif units <= 200 :
    bill = (100 * 5) + (units - 100) * 7

elif units <= 300 :
    bill = (100 * 5) + (100 * 7) + (units - 200) * 8

else :
    bill = (100 * 5) + (100 * 7) + (100 * 8) + (units - 300) * 10

total_bill = bill + 100

print("\n--- Electricity Bill ---")
print("Customer Name:", name)
print("Consumed Units:", units)
print("Total Bill: Rs.", total_bill)
