'''<p>Create 'expense_matrix.py' with a nested list `expenses` of 6 rows (January to June) and 4 
columns (food, transport, rent share, entertainment), with every amount between ₹500 and ₹15,000.
 Use a list comprehension to build `month_totals`, one total per row, and print each month with 
 its total. Hint: `[sum(row) for row in expenses]`; `sum()` adds up the numbers in a list.</p>
'''
months = ["January", "February", "March", "April", "May", "June"]
expenses = [
    [3000, 1000, 5000, 1500],
    [4000, 1200, 5000, 2000],
    [3500, 800, 5000, 2500],
    [4500, 1000, 5000, 1800],
    [5000, 1500, 5000, 2000],
    [4000, 1200, 5000, 2500]
]
month_totals = [sum(row) for row in expenses]
for i in range(len(months)):
    print(months[i], ":", month_totals[i])