'''p>Create 'canteen_lambdas.py' with a list `menu` of 8 tuples for a fictional college canteen:
 (item name, price in ₹, is_veg True or False). Write one lambda that takes a menu tuple and 
 returns a tuple of the item name in capitals and its price with 5% GST rounded to 2 decimals.
  Use `map()` with it and print the results. Hint: `map()` returns an iterator; wrap it in 
  `list()` before printing.</p>
'''

menu = [
    ("Pizza", 100, True),
    ("Burger", 80, True),
    ("Sandwich", 50, True),
    ("French Fries", 40, True),
    ("Coffee", 30, True),
    ("Cold Drink", 60, False),
    ("Pasta", 120, True),
    ("Noodles", 90, False)
]
gst = lambda item: (item[0].upper(), round(item[1] * 1.05, 2))
result = list(map(gst, menu))
print("Menu with 5% GST:")
print(result)
