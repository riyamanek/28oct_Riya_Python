'''<p>Add a 'Top 3 costliest items' section to 'kirana_bill.py'. Combine `line_totals` and `items`
 with `zip()` into a list of (amount, name) tuples, order it from highest to lowest with `sorted()`
   and `reverse=True`, and print the first three. Hint: Tuples are compared from the first element,
     so the amount must come first. Constraint: Do not use the `key` argument.</p>
'''


items=['Rice','Wheat','oil','butter','corn-flour','Milk','Sugar','coffee']
prices=[90,50,500,200,60,80,110,50]
qty=[2,4,5,1,1,3,1.5,1]

line_totals=[]

for item, price, quantity in zip(items, prices, qty):
    amount=round(price*quantity,2)
    gst=round(amount*5/100,2)
    final_amount=round(amount+gst,2)
    line_totals.append(final_amount)

costly_item=list(zip(line_totals, items))
costly_item=sorted(costly_item, reverse=True)

print("Top 3 Costliest Items")

for amount, name in costly_item[:3]:
    print(name, "=", amount)
