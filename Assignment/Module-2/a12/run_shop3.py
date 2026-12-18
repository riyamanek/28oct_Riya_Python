'''p>Edit `hardware_shop/__init__.py` so it imports `add_item`, `low_stock`, `gst_amount` and 
`cart_total` and sets `shop_name` to a shop name you invent. Rewrite 'run_shop.py' to use only 
`from hardware_shop import ...`, print `shop_name`, and run two carts, one valid and one containing
 an item that is not in stock. Paste both outputs as a comment at the end of 'run_shop.py'. Hint:
  Inside `__init__.py`, write `from .stock import add_item`; the dot means this package.</p>
  '''
from hardware_shop import add_item, low_stock, gst_amount, cart_total, shop_name
inventory = {}
add_item(inventory, "Hammer", 10, 250)
add_item(inventory, "Screwdriver", 3, 120)
add_item(inventory, "Drill", 4, 1500)
add_item(inventory, "Wrench", 8, 300)
add_item(inventory, "Nails", 2, 50)
add_item(inventory, "Pliers", 6, 200)
print("Shop Name:", shop_name)
print("Low Stock Items:", low_stock(inventory))
cart1 = {
    "Hammer": 2,
    "Screwdriver": 1,
    "Drill": 1
}
print("\nFirst Cart:")
total1 = cart_total(inventory, cart1)
print("Total Including GST: ₹", total1)
cart2 = {
    "Hammer": 1,
    "Tape": 2
}
print("\nSecond Cart:")
total2 = cart_total(inventory, cart2)
print("Total Including GST: ₹", total2)
