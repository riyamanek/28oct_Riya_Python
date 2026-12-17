'''<p>Add a lambda to 'canteen_lambdas.py' that is `True` only for vegetarian items priced at ₹60
 or less. Use it with `filter()` on `menu` and print the items that remain. Make sure at least 3
 items pass and at least 3 fail the test. Hint: `filter()` also returns an iterator, so convert
 it with `list()`.</p>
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
check = lambda item: item[2] == True and item[1] <= 60
result = list(filter(check, menu))
print("Vegetarian items under ₹60:")
print(result)
