def display_menu(menu):
    print("\n========== MENU ==========")
    for item, price in menu.items():
        print(f"● {item:<12} — Tk. {price}")
    print("==========================\n")

def take_order(menu):
    order = {}
    display_menu(menu)
    
    while True:
        item_input = input("Enter the item you want to order (or type 'done' to finish): ").strip().title()
        if item_input.lower() == 'done':
            break
        
        if item_input not in menu:
            print("Sorry, that item is not on the menu. Please choose a valid item.")
            continue
            
        try:
            quantity = int(input(f"How many {item_input}s would you like? "))
            if quantity <= 0:
                print("Quantity must be a positive integer.")
                continue
        except ValueError:
            print("Invalid input. Please enter a valid number for quantity.")
            continue
            
        order[item_input] = order.get(item_input, 0) + quantity
        print(f"Added {quantity} x {item_input} to your cart.\n")
        
    return order

def generate_bill(order, menu):
    if not order:
        print("No items ordered. Thank you for visiting!")
        return

    print("\n" + "="*40)
    print("            ITEMIZED BILL")
    print("="*40)
    print(f"{'Item':<15} {'Qty':<5} {'Price':<8} {'Total (Tk.)':<10}")
    print("-"*40)
    
    subtotal = 0.0
    for item, qty in order.items():
        price = menu[item]
        item_total = price * qty
        subtotal += item_total
        print(f"{item:<15} {qty:<5} {price:<8} {item_total:<10.2f}")
        
    print("-"*40)
    print(f"{'Subtotal:':<30} Tk. {subtotal:>7.2f}")
    
    # Apply 10% discount if subtotal exceeds Tk. 1,000
    discount = 0.0
    if subtotal > 1000:
        discount = subtotal * 0.10
        print(f"{'10% Discount:':<30} Tk. -{discount:>6.2f}")
        
    discounted_subtotal = subtotal - discount
    vat = discounted_subtotal * 0.05
    print(f"{'5% VAT:':<30} Tk. {vat:>7.2f}")
    
    grand_total = discounted_subtotal + vat
    print("="*40)
    print(f"{'Grand Total:':<30} Tk. {grand_total:>7.2f}")
    print("="*40)
    print("      Thank you! Please visit again.  ")
    print("="*40)

# Initialize menu
menu = {
    "Burger": 250,
    "Pizza": 500,
    "Pasta": 300,
    "Coffee": 120,
    "Sandwich": 180
}

# Run the order management system
customer_order = take_order(menu)
generate_bill(customer_order, menu) 

