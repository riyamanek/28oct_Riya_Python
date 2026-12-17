'''<p>Finish 'tiffin_delivery_desk.py' with a loop that takes 3 orders and prints a bill for each:
 order ID, distance, bags, free tiffins, delivery charge, discount and total at ₹70 for each paid
tiffin. Test with a customer at (3, 4) for 10 tiffins, at (12, 5) for 23 tiffins and at (0, 0)
for 1 tiffin. Paste the outputs as a comment at the end of the file; the random parts will 
 differ on every run.</p>'''

import math
import random
for i in range(3):
    print("\n----- Tiffin Order", i + 1, "-----")
    x = int(input("Enter customer X coordinate: "))
    y = int(input("Enter customer Y coordinate: "))
    tiffins = int(input("Enter number of tiffins: "))
    distance = math.sqrt(x**2 + y**2)
    bags = math.ceil(tiffins / 4)
    free_tiffins = math.floor(tiffins / 5)
    paid_tiffins = tiffins - free_tiffins
    if distance <= 5:
        delivery_charge = 0
    else:
        delivery_charge = math.ceil(distance) * 10
    order_id = random.randint(1000, 9999)
    lucky_value = random.random()
    if lucky_value < 0.2:
        discount = 50
    else:
        discount = 0
    total = (paid_tiffins * 70) + delivery_charge - discount
    print("\n========== BILL ==========")
    print("Order ID: TF-" + str(order_id))
    print("Distance:", round(distance, 1), "km")
    print("Bags needed:", bags)
    print("Free tiffins:", free_tiffins)
    print("Delivery charge: ₹", delivery_charge)
    print("Lucky draw value:", round(lucky_value, 2))
    print("Discount: ₹", discount)
    print("Total amount: ₹", total)
    print("==========================")
