'''<p>Add a module `pricing.py` to the `hardware_shop` package with `gst_amount(price, rate=18)`
 and `cart_total(inventory, cart)`, where `cart` is a dictionary of item name to quantity bought. 
 `cart_total` returns the total including GST, rounded to 2 decimals, and prints a message and 
 skips any cart item missing from the inventory. Import `pricing` in 'run_shop.py' and print the 
 total for a cart of 3 items. Constraint: Use an `if ... in` check; do not use try/except.</p>
'''
from hardware_shop import stock
from hardware_shop import pricing
inventory = {}
stock.add_item(inventory, "Hammer", 10, 250)
stock.add_item(inventory, "Screwdriver", 3, 120)
stock.add_item(inventory, "Drill", 4, 1500)
stock.add_item(inventory, "Wrench", 8, 300)
stock.add_item(inventory, "Nails", 2, 50)
stock.add_item(inventory, "Pliers", 6, 200)
print("Inventory:", inventory)
print("Low Stock Items:", stock.low_stock(inventory))
cart = {
    "Hammer": 2,
    "Screwdriver": 1,
    "Drill": 1
}
total = pricing.cart_total(inventory, cart)
print("Cart Total Including GST: ₹", total)
