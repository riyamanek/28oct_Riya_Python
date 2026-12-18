'''<p>Finish 'expense_matrix.py' by building `savings_plan`, a nested list in which the transport
 and entertainment amounts are cut by 10% (rounded to a whole rupee) and the other columns stay
 the same, using a nested comprehension with a conditional expression. Print the old and new
 total for every month. Paste the output as a comment at the end of the file. Constraint: 
 Do not use `append()` or loops outside comprehensions for this step.</p>'''

expenses = [
    [3000, 1500, 5000, 1000],
    [3500, 1200, 5000, 1500],
    [4000, 1800, 5000, 1200],
    [3200, 1500, 5000, 1800],
    [4500, 2000, 5000, 1500],
    [3800, 1700, 5000, 1300]
]
months = ["January", "February", "March", "April", "May", "June"]
savings_plan = [
    [round(amount * 0.9) if c == 1 or c == 3 else amount
     for c, amount in enumerate(row)]
    for row in expenses
]
old_totals = [sum(row) for row in expenses]
new_totals = [sum(row) for row in savings_plan]
for i in range(6):
    print(months[i])
    print("Old Total:", old_totals[i])
    print("New Total:", new_totals[i])