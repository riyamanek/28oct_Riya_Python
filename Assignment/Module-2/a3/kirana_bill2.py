'''<p>Extend 'kirana_bill.py' to add 5% GST on every line. Build a new list `line_totals` with a 
loop, where each GST-inclusive line amount is rounded to 2 decimals, and print the bill total and 
the total GST. Hint: Round each line before adding it to the total, so that the printed lines add 
up to the printed total.</p>
'''

items=['Rice','Wheat','oil','butter','corn-flour','Milk','Sugar','coffee']
prices=[90,50,500,200,60,80,110,50]
qty=[2,4,5,1,1,3,1.5,1]
line_totals=[]
total=0
total_gst=0

for items,prices,qty in zip(items,prices,qty):
    amount=round(prices*qty,2)
    gst=round(amount*5/100,2)
    final_amount=round(amount+gst,2)
    line_totals.append(final_amount)

    total=total+final_amount
    total_gst=total_gst+gst

    print(items,"=",final_amount)
print("Bill Total =",total)
print("Total Gst =",total_gst)



