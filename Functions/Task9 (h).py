products = {
    "Laptop": 1000,
    "Smartphone": 500,
    "Tablet": 300,
}

# Increase the price by 10% for all products
for product in products:
    products[product] *= 1.10

print("Updated Product Prices : ", products)