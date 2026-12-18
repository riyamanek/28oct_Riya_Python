from hardware_shop import stock
inventory = {}
stock.add_item(inventory, "Hammer", 10, 250)
stock.add_item(inventory, "Screwdriver", 3, 120)
stock.add_item(inventory, "Drill", 4, 1500)
stock.add_item(inventory, "Wrench", 8, 300)
stock.add_item(inventory, "Nails", 2, 50)
stock.add_item(inventory, "Pliers", 6, 200)
print("Inventory:", inventory)
print("Low Stock Items:", stock.low_stock(inventory))
