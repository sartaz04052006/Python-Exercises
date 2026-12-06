amount = float(input("Enter the purchase amount : "))

if amount <= 1000 :
    discount = 0

elif amount <= 5000 :
    discount = amount * 0.05

elif amount <= 10000 :
    discount = amount * 0.10

else :
    discount = amount * 0.15

after_discount = amount - discount

if after_discount < 3000 :
    delivery_charge = 100

else :
    delivery_charge = 0

final_amount = after_discount + delivery_charge

print("\n--- Shopping Bill ---")
print("Purchase Amount : $", amount)
print("Discount : $", discount)
print("Amount after Discount : $", after_discount)
print("Delivery Charge : $", delivery_charge)
print("Final Amount : $", final_amount)
print("\nThank you for shopping with us!")
print("Have a great day!")
