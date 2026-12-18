def gst_amount(price, rate=18):
    return price * rate / 100
def cart_total(inventory, cart):
    total = 0
    for name in cart:
        if name in inventory:
            price = inventory[name]['price']
            qty = cart[name]

            amount = price * qty
            gst = gst_amount(amount)

            total = total + amount + gst

        else:
            print(name, "is not available in inventory")

    return round(total, 2)
