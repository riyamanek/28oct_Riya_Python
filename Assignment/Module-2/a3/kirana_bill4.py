'''<p>Finish 'kirana_bill.py' by building a list `premium_items` with the names of items priced
 above ₹100, arranging it A to Z with `.sort()`, and printing it under 'Premium items'. Make sure 
 at least 3 of your items cost more than ₹100. Run the whole program and paste the output as a 
 comment at the end of the file. Hint: `.sort()` returns None, so write `premium_items.sort()`
 on its own line.</p>'''

items=['Rice','Wheat','oil','butter','corn-flour','Milk','Sugar','coffee']
prices=[90,50,500,200,60,80,110,50]
qty=[2,4,5,1,1,3,1.5,1]

line_totals=[]


for item,price,quantity in zip(items,prices,qty):
    amount=round(price*quantity,2)
    line_totals.append(amount)

premium_items=[]

for i in range(len(items)):
    if prices[i]>100:
        premium_items.append(items[i])

premium_items.sort()

print("Premium Items:-",premium_items)


