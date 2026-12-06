def add_or_update_product(inventory, prod_id, name, price, qty):
    if prod_id in inventory:
        # Update quantity and optionally update name and price
        inventory[prod_id]['quantity'] += qty
        inventory[prod_id]['price'] = price
        print(f"Updated {name} (ID: {prod_id}) quantity by {qty}. New quantity: {inventory[prod_id]['quantity']}")
    else:
        # Add as a new product
        inventory[prod_id] = {
            'name': name,
            'price': float(price),
            'quantity': int(qty)
        }
        print(f"Added new product: {name} (ID: {prod_id}) with {qty} units.")

def search_product(inventory, prod_id):
    print(f"\n--- Searching for Product ID: {prod_id} ---")
    if prod_id in inventory:
        prod = inventory[prod_id]
        print(f"Found -> Name: {prod['name']} | Price: Tk. {prod['price']:.2f} | Quantity: {prod['quantity']}")
    else:
        print(f"Product with ID {prod_id} not found in inventory.")

def display_all_products(inventory):
    print("\n================ Current Inventory ================")
    print(f"{'ID':<8} {'Product Name':<20} {'Unit Price (Tk.)':<18} {'Quantity':<10}")
    print("-" * 60)
    for prod_id, details in inventory.items():
        print(f"{prod_id:<8} {details['name']:<20} {details['price']:<18.2f} {details['quantity']:<10}")
    print("====================================================\n")

def check_low_stock(inventory, threshold=5):
    print(f"\n--- Low Stock Alert (Fewer than {threshold} units) ---")
    low_stock_items = []
    for prod_id, details in inventory.items():
        if details['quantity'] < threshold:
            low_stock_items.append(details['name'])
            print(f"ALERT: '{details['name']}' (ID: {prod_id}) is low on stock! Only {details['quantity']} units left.")
    if not low_stock_items:
        print("All products are well stocked!")

def calculate_total_value(inventory):
    total_value = sum(details['price'] * details['quantity'] for details in inventory.values())
    print(f"\nTotal Inventory Value: Tk. {total_value:,.2f}")
    return total_value

# --- Demo and Testing ---
# Initialize inventory dictionary
shop_inventory = {}

# Add products
print("=== Adding / Updating Products ===")
add_or_update_product(shop_inventory, "P001", "Notebook", 50, 15)
add_or_update_product(shop_inventory, "P002", "Gel Pen", 15, 4)       # Low stock item
add_or_update_product(shop_inventory, "P003", "Backpack", 1200, 8)
add_or_update_product(shop_inventory, "P004", "Water Bottle", 350, 3) # Low stock item
add_or_update_product(shop_inventory, "P005", "Calculator", 850, 10)

# Update product quantities
add_or_update_product(shop_inventory, "P002", "Gel Pen", 15, 10)     # No longer low stock

# Display inventory
display_all_products(shop_inventory)

# Search for a product
search_product(shop_inventory, "P003")
search_product(shop_inventory, "P999") # Searching for non-existent item

# Identify products with fewer than 5 units
check_low_stock(shop_inventory)

# Calculate and display total inventory value
calculate_total_value(shop_inventory)
