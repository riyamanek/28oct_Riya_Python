'''<p>Create a package folder named `hardware_shop` with an empty `__init__.py` and a module `stock.
py`. In `stock.py` write `add_item(inventory, name, qty, price)`, which stores name: {'qty': qty, 
'price': price} in a dictionary, and `low_stock(inventory, limit=5)`, which returns the names of 
items with quantity at or below the limit. In 'run_shop.py', saved next to the folder, import 
`stock` from the package, add 6 fictional items and print the low-stock names. Hint: Run 'run_shop.
py' from the folder that contains `hardware_shop`.</p>
'''
def add_item(inventory, name, qty, price):
    inventory[name] = {
        'qty': qty,
        'price': price
    }
def low_stock(inventory, limit=5):
    low_items = []

    for name in inventory:
        if inventory[name]['qty'] <= limit:
            low_items.append(name)
    return low_items
